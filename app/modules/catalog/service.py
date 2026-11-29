from urllib.parse import urlsplit
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.models import Application, Category

def safe_url(value: str) -> bool:
    if not value or any(ord(c) <= 32 or ord(c) == 127 for c in value) or "\\" in value:
        return False
    try:
        parsed = urlsplit(value)
        return (parsed.scheme in {"http", "https"} and bool(parsed.hostname)
                and parsed.username is None and parsed.password is None)
    except ValueError:
        return False

def public_catalog(session: Session, query: str = "", category: int | None = None):
    # H1 deliberately has no private catalog endpoint or client-side role switch.
    stmt = (select(Application, Category).join(Category)
            .where(Application.enabled.is_(True), Application.visibility == "public")
            .order_by(Category.position, Category.name, Application.position, Application.name, Application.id))
    result = []
    needle = query.casefold().strip()
    for app, group in session.execute(stmt):
        if not safe_url(app.url):
            continue
        if category is not None and group.id != category:
            continue
        if needle and needle not in " ".join((app.name, app.description, app.url, group.name)).casefold():
            continue
        result.append({"id": app.id, "name": app.name, "description": app.description,
                       "url": app.url, "category_id": group.id, "category": group.name,
                       "icon": app.icon})
    return result
