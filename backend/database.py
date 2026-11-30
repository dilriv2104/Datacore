"""
Conexion a la base de datos.

No usa Docker: se conecta directo a un PostgreSQL que ya
esta corriendo en tu computador (o en un servidor), leyendo
la URL desde el archivo .env.
"""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "Falta DATABASE_URL en backend/.env. Copia .env.example a .env y configura PostgreSQL."
    )

def normalizar_url(url: str) -> str:
    """Fuerza el driver psycopg 3 en cualquier URL de PostgreSQL.

    Railway entrega postgres:// o postgresql://, que SQLAlchemy asocia a
    psycopg2 (no instalado). Tambien se corrige postgresql+psycopg2://.
    """
    url = url.strip()
    for prefijo in ("postgresql+psycopg2://", "postgres://", "postgresql://"):
        if url.startswith(prefijo):
            return "postgresql+psycopg://" + url[len(prefijo):]
    return url


DATABASE_URL = normalizar_url(DATABASE_URL)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """
    Dependencia de FastAPI: abre una sesion de base de datos
    por cada request y la cierra automaticamente al terminar.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def guardar_cambios(db):
    """Confirma una transaccion; si PostgreSQL falla, revierte los cambios."""
    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
