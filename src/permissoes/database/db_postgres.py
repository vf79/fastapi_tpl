from sqlmodel import Session, create_engine

from permissoes.config import settings

USER = settings.POSTGRES_USER
PASSWORD = settings.POSTGRES_PASS
HOST = settings.POSTGRES_HOST
PORT = settings.POSTGRES_PORT
DATABASE_NAME = settings.POSTGRES_DBNAME

POSTGRES_URL = f"postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE_NAME}"

engine = create_engine(POSTGRES_URL, echo=settings.DEBUG)
SessionLocal = Session(autocommit=False, autoflush=False, bind=engine)
