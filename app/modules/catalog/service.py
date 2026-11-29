from urllib.parse import urlsplit
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.models import Application, Category

def safe_url(value: str) -> bool:
    if not value or any(ord(c) <= 32 or ord(c) == 127 for c in value) or "\\" in value:
        return False
    try:
        parsed = urlsplit(value)
        _ = parsed.port  # Reject malformed or out-of-range ports.
        return (parsed.scheme in {"http", "https"} and bool(parsed.hostname)
                and parsed.username is None and parsed.password is None)
    except ValueError:
        return False

def public_catalog(session: Session, role: str | None = None):
    allowed = ["public"]
    if role in {"user", "admin"}:
        allowed.append("private")
    if role == "admin":
        allowed.append("admin")
    stmt = (select(Application, Category).join(Category)
            .where(Application.enabled.is_(True), Application.visibility.in_(allowed))
            .order_by(Category.position, Category.name, Application.position, Application.name, Application.id))
    result = []
    for app, group in session.execute(stmt):
        if not safe_url(app.url):
            continue
        result.append({"id": app.id, "name": app.name, "description": app.description,
                       "url": app.url, "category_id": group.id, "category": group.name,
                       "icon": app.icon, "visibility": app.visibility})
    return result


def filter_catalog(items, query: str = "", category: int | None = None):
    needle = query.casefold().strip()
    return [item for item in items
            if (category is None or item["category_id"] == category)
            and (not needle or needle in " ".join(item[key] for key in ("name", "description", "url", "category")).casefold())]
