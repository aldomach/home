"""Interactive provisioning; never pass passwords on the command line."""
import argparse
import getpass
import re
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.config import database_path
from app.database.session import make_engine
from app.database.models import User
from app.modules.auth.service import HASHER

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("username")
    parser.add_argument("--role", choices=["user", "admin"], default="user")
    args = parser.parse_args()
    name = args.username.strip().casefold()
    if not re.fullmatch(r"[a-z0-9_.-]{3,80}", name):
        parser.error("Usuario: 3-80 caracteres alfanuméricos, punto, guion o subrayado")
    password = getpass.getpass("Contraseña (mínimo 14 caracteres): ")
    if not 14 <= len(password) <= 256 or password != getpass.getpass("Repetir contraseña: "):
        parser.error("Contraseña inválida o no coincide")
    engine = make_engine(database_path())
    with Session(engine) as db:
        if db.scalar(select(User).where(User.username == name)):
            parser.error("El usuario ya existe")
        db.add(User(username=name, password_hash=HASHER.hash(password), role=args.role, enabled=True))
        db.commit()
    engine.dispose()
    print("Usuario creado")

if __name__ == "__main__":
    main()
