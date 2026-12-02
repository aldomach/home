import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from alembic.config import Config
from alembic import command
from app.main import create_app
from app.database.session import make_engine
from app.database.models import Category, Application

@pytest.fixture
def client(tmp_path, monkeypatch):
    path = tmp_path / "test.db"
    monkeypatch.setenv("HOME_DB_PATH", str(path))
    command.upgrade(Config("alembic.ini"), "head")
    engine = make_engine(path)
    with Session(engine) as db:
        public = Category(name="Public")
        private = Category(name="Secret category")
        db.add_all([public, private])
        db.flush()
        for name, url, visibility, enabled, group in [
            ("Public blog", "https://example.org", "public", True, public),
            ("Secret private", "https://private.example.invalid", "private", True, private),
            ("Secret admin", "https://admin.example.invalid", "admin", True, private),
            ("Secret hidden", "https://hidden.example.invalid", "public", False, private),
            ("Unsafe link", "javascript:alert(1)", "public", True, private),
        ]:
            db.add(Application(name=name, url=url, visibility=visibility, enabled=enabled, category_id=group.id))
        db.commit()
    engine.dispose()
    with TestClient(create_app(path)) as test:
        yield test

def test_public_only(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Public blog" in response.text
    for secret in ("Secret", "private.example", "admin.example", "hidden.example", "javascript:alert"):
        assert secret not in response.text
    assert response.headers["cache-control"] == "no-store"

def test_search_and_category(client):
    assert "Public blog" in client.get("/", params={"q": "BLOG"}).text
    assert "Public blog" not in client.get("/", params={"q": "Secret"}).text
    assert "Secret" not in client.get("/", params={"q": "Secret", "category": 2}).text.replace('value="Secret"', '')
    assert "Public blog" not in client.get("/", params={"category": 2}).text

def test_no_private_routes(client):
    for path in ("/api/v1/applications", "/openapi.json"):
        assert client.get(path).status_code == 404
    assert client.get("/admin", follow_redirects=False).status_code == 303

def test_health(client):
    assert client.get("/healthz").json() == {"status": "ok"}


def test_empty_category_form(client):
    response = client.get("/", params={"category": "", "q": ""})
    assert response.status_code == 200
    assert "Public blog" in response.text

def test_search_escapes_html(client):
    response = client.get("/", params={"q": "<script>alert(1)</script>"})
    assert response.status_code == 200
    assert "<script>alert(1)</script>" not in response.text
    assert "&lt;script&gt;" in response.text

def test_url_validation():
    from app.modules.catalog.service import safe_url
    for url in ["javascript:alert(1)", "//example.org", "https://user:pass@example.org", "https://example.org:99999", "https://example.org:abc", "https://example.org/\n"]:
        assert not safe_url(url)
    assert safe_url("https://example.org:8443/path")

def test_persistence(tmp_path, monkeypatch):
    path = tmp_path / "persist.db"
    monkeypatch.setenv("HOME_DB_PATH", str(path))
    command.upgrade(Config("alembic.ini"), "head")
    engine = make_engine(path)
    with Session(engine) as db:
        category = Category(name="Persistencia")
        db.add(category)
        db.flush()
        db.add(Application(name="Persisted", url="https://example.org", category_id=category.id, enabled=True, visibility="public"))
        db.commit()
    engine.dispose()
    command.upgrade(Config("alembic.ini"), "head")
    with TestClient(create_app(path)) as test:
        assert "Persisted" in test.get("/").text
