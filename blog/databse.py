import os

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
DATABASE_URL = os.environ.get("NEON_DATABASE_URL", "sqlite:///./blog.db")

if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine_url = DATABASE_URL
# If using a modern psycopg (v3) driver, SQLAlchemy expects the URL scheme
# to be 'postgresql+psycopg://'. Prefer that when psycopg is installed.
try:
    import psycopg  # type: ignore
    if DATABASE_URL.startswith("postgresql://"):
        engine_url = DATABASE_URL.replace("postgresql://", "postgresql+psycopg://", 1)
except Exception:
    pass

ENGINE_DATABASE_URL = engine_url

engine = create_engine(ENGINE_DATABASE_URL, connect_args=connect_args)

sessionlocal = sessionmaker(bind =engine, autoflush=False , autocommit =False)

base = declarative_base()

def get_db():
    db =sessionlocal()      
    
    try:
        yield db
    finally:
        db.close()
