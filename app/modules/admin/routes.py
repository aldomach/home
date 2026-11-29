from fastapi import APIRouter, Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy import select, func, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database.models import Application, Category
from app.modules.auth import service as auth
from app.modules.catalog.service import safe_url

ICONS = {"link": "↗", "book": "▤", "server": "▣", "mail": "✉", "rss": "◉", "activity": "∿", "code": "⌘", "folder": "▰"}
VISIBILITY = {"private": "Privado", "public": "Público", "admin": "Administrativo"}

def router(engine, templates):
    api = APIRouter(prefix="/admin")

    def require(db, request, csrf=None, write=False):
        user, login = auth.current(db, request.cookies.get(auth.COOKIE))
        if not user or user.role != "admin":
            raise HTTPException(403, "Acceso restringido")
        if write and not auth.same(csrf, login.csrf_token):
            raise HTTPException(403, "Solicitud no válida")
        return login

    def begin(db, request, csrf):
        db.execute(text("BEGIN IMMEDIATE"))
        require(db, request, csrf, write=True)

    def save(db):
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(409, "El registro está duplicado o tiene relaciones pendientes")

    def done():
        return RedirectResponse("/admin", status_code=303)

    @api.get("")
    def dashboard(request: Request):
        with Session(engine) as db:
            user, login = auth.current(db, request.cookies.get(auth.COOKIE))
            if not user:
                return RedirectResponse("/login", status_code=303)
            if user.role != "admin":
                raise HTTPException(403, "Acceso restringido")
            groups = list(db.scalars(select(Category).order_by(Category.position, Category.name)))
            apps = list(db.execute(select(Application, Category).join(Category).order_by(Category.position, Application.position, Application.name)))
            return templates.TemplateResponse(request=request, name="admin.html", context={"groups": groups, "apps": apps, "csrf": login.csrf_token, "visibility": VISIBILITY, "icons": ICONS})

    @api.post("/categories/save")
    def category_save(request: Request, csrf: str = Form(..., max_length=128), name: str = Form(..., min_length=1, max_length=100), position: int = Form(0, ge=0, le=99999), item_id: int = Form(0, ge=0)):
        with Session(engine) as db:
            begin(db, request, csrf)
            name = name.strip()
            if not name:
                raise HTTPException(422, "Nombre requerido")
            group = db.get(Category, item_id) if item_id else Category()
            if group is None:
                raise HTTPException(404, "Categoría inexistente")
            group.name, group.position = name, position
            db.add(group)
            save(db)
        return done()

    @api.post("/categories/{item_id}/delete")
    def category_delete(request: Request, item_id: int, csrf: str = Form(..., max_length=128), confirm: str = Form("")):
        with Session(engine) as db:
            begin(db, request, csrf)
            if confirm != "yes":
                raise HTTPException(422, "Confirmación requerida")
            group = db.get(Category, item_id)
            if group is None:
                raise HTTPException(404, "Categoría inexistente")
            if db.scalar(select(func.count()).select_from(Application).where(Application.category_id == item_id)):
                raise HTTPException(409, "La categoría contiene aplicaciones")
            db.delete(group)
            save(db)
        return done()

    @api.post("/applications/save")
    def application_save(request: Request, csrf: str = Form(..., max_length=128),
        name: str = Form(..., min_length=1, max_length=150), url: str = Form(..., max_length=2048),
        category_id: int = Form(..., ge=1), description: str = Form("", max_length=2000),
        visibility: str = Form("private"), enabled: bool = Form(False),
        position: int = Form(0, ge=0, le=99999), icon: str = Form("link"),
        item_id: int = Form(0, ge=0)):
        with Session(engine) as db:
            begin(db, request, csrf)
            name, url = name.strip(), url.strip()
            if not name or not safe_url(url) or visibility not in VISIBILITY or icon not in ICONS:
                raise HTTPException(422, "Datos de aplicación inválidos")
            if db.get(Category, category_id) is None:
                raise HTTPException(422, "Categoría inexistente")
            item = db.get(Application, item_id) if item_id else Application()
            if item is None:
                raise HTTPException(404, "Aplicación inexistente")
            item.name, item.url, item.category_id = name, url, category_id
            item.description, item.visibility, item.enabled = description.strip(), visibility, enabled
            item.position, item.icon = position, icon
            db.add(item)
            save(db)
        return done()

    @api.post("/applications/{item_id}/delete")
    def application_delete(request: Request, item_id: int, csrf: str = Form(..., max_length=128), confirm: str = Form("")):
        with Session(engine) as db:
            begin(db, request, csrf)
            if confirm != "yes":
                raise HTTPException(422, "Confirmación requerida")
            item = db.get(Application, item_id)
            if item is None:
                raise HTTPException(404, "Aplicación inexistente")
            db.delete(item)
            save(db)
        return done()

    return api
