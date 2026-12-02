import re
import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.main import create_app
from app.database.session import make_engine
from app.database.models import User, Category, Application, LoginSession
from app.modules.auth.service import HASHER, COOKIE

@pytest.fixture
def setup(tmp_path, monkeypatch):
    path = tmp_path / "auth.db"
    monkeypatch.setenv("HOME_DB_PATH", str(path))
    command.upgrade(Config("alembic.ini"), "head")
    engine = make_engine(path)
    with Session(engine) as db:
        group = Category(name="Restricted category")
        db.add(group)
        db.flush()
        for role in ("user", "admin"):
            db.add(User(username=role, role=role, password_hash=HASHER.hash("test-only-password"), enabled=True))
        for visibility in ("private", "admin"):
            db.add(Application(name=visibility + " item", url="https://" + visibility + ".example.invalid", category_id=group.id, visibility=visibility, enabled=True))
        db.commit()
    with TestClient(create_app(path), base_url="https://testserver") as client:
        yield client, engine
    engine.dispose()

def csrf(response):
    return re.search(r'name="csrf" value="([^"]+)"', response.text).group(1)

def login(client, role="user", password="test-only-password"):
    token = csrf(client.get("/login"))
    return client.post("/login", data={"username":role,"password":password,"csrf":token}, follow_redirects=False)

def test_roles_and_logout(setup):
    client, engine = setup
    assert "Restricted category" not in client.get("/").text
    assert client.get("/admin", follow_redirects=False).status_code == 303
    response = login(client)
    assert response.status_code == 303
    header = response.headers.get_list("set-cookie")[0].lower()
    assert "secure" in header and "httponly" in header and "samesite=strict" in header and "domain=" not in header
    page = client.get("/")
    assert "private item" in page.text and "admin item" not in page.text
    assert client.get("/admin").status_code == 403
    raw = client.cookies.get(COOKIE)
    with Session(engine) as db:
        stored = db.scalar(select(LoginSession))
        assert stored.token_hash != raw
    assert client.post("/logout", data={"csrf":"wrong"}).status_code == 403
    assert client.post("/logout", data={"csrf":csrf(page)}, follow_redirects=False).status_code == 303
    client.cookies.set(COOKIE, raw)
    assert "private item" not in client.get("/").text
    client.cookies.clear()
    assert login(client, "admin").status_code == 303
    assert "admin item" in client.get("/").text
    assert client.get("/admin").status_code == 200

def test_login_csrf_and_rate_limit(setup):
    client, _ = setup
    assert client.post("/login", data={"username":"user","password":"test-only-password","csrf":"wrong"}).status_code == 403
    for _ in range(8):
        assert login(client, password="incorrect").status_code == 401
    assert login(client).status_code == 429

def test_disabled_user_revokes_access(setup):
    client, engine = setup
    assert login(client).status_code == 303
    with Session(engine) as db:
        user = db.scalar(select(User).where(User.username == "user"))
        user.enabled = False
        db.commit()
    assert "private item" not in client.get("/").text


def test_admin_crud(setup):
    client, engine = setup
    assert login(client, "admin").status_code == 303
    token = csrf(client.get("/admin"))
    def post(path, **data):
        return client.post("/admin/" + path, data={"csrf":token, **data}, follow_redirects=False)
    assert post("categories/save", name="New category", position=2).status_code == 303
    with Session(engine) as db:
        group = db.scalar(select(Category).where(Category.name == "New category"))
        gid = group.id
    assert post("applications/save", name="New item", url="https://example.org", category_id=gid).status_code == 303
    with Session(engine) as db:
        item = db.scalar(select(Application).where(Application.name == "New item"))
        assert item.visibility == "private" and not item.enabled
        iid = item.id
    assert "New item" not in client.get("/").text
    assert post("applications/save", item_id=iid, name="Edited item", url="https://example.org", category_id=gid, enabled="true", visibility="public", icon="server").status_code == 303
    assert "Edited item" in client.get("/").text
    assert post("categories/save", item_id=gid, name="Renamed category").status_code == 303
    assert "Renamed category" in client.get("/").text
    assert post("categories/"+str(gid)+"/delete", confirm="yes").status_code == 409
    assert post("applications/"+str(iid)+"/delete").status_code == 422
    assert post("applications/"+str(iid)+"/delete", confirm="yes").status_code == 303
    assert post("categories/"+str(gid)+"/delete", confirm="yes").status_code == 303
    assert "Edited item" not in client.get("/").text

def test_admin_write_authorization(setup):
    client, engine = setup
    data = {"name":"Unauthorized", "csrf":"wrong"}
    assert client.post("/admin/categories/save", data=data).status_code == 403
    assert login(client).status_code == 303
    data["csrf"] = csrf(client.get("/"))
    assert client.post("/admin/categories/save", data=data).status_code == 403
    assert login(client, "admin").status_code == 303
    assert client.post("/admin/categories/save", data=data).status_code == 403
    with Session(engine) as db:
        assert db.scalar(select(Category).where(Category.name == "Unauthorized")) is None

def test_admin_invalid_values(setup):
    client, _ = setup
    assert login(client, "admin").status_code == 303
    token = csrf(client.get("/admin"))
    data = {"csrf":token,"name":"Invalid","url":"javascript:alert(1)","category_id":1}
    assert client.post("/admin/applications/save", data=data).status_code == 422
    data.update(url="https://example.org", visibility="unknown")
    assert client.post("/admin/applications/save", data=data).status_code == 422
    data.update(visibility="private", category_id=99999)
    assert client.post("/admin/applications/save", data=data).status_code == 422
