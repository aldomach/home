"""Explicit local demo seed. No private service inventory."""
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.config import database_path
from app.database.session import make_engine
from app.database.models import Category, Application

def main():
    engine = make_engine(database_path())
    with Session(engine) as session:
        group = session.scalar(select(Category).where(Category.name == "Web y publicaciones"))
        if group is None:
            group = Category(name="Web y publicaciones")
            session.add(group)
            session.flush()
        if session.scalar(select(Application.id).where(Application.url == "https://aldo.net.ar")) is None:
            session.add(Application(name="Blog personal", description="Artículos y publicaciones", url="https://aldo.net.ar", category_id=group.id, visibility="public", enabled=True, icon="book"))
        session.commit()
    engine.dispose()

if __name__ == "__main__":
    main()
