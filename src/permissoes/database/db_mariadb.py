from sqlmodel import Session, create_engine

from permissoes.config import settings

USER = settings.MARIADB_USER
PASSWORD = settings.MARIADB_PASS
HOST = settings.MARIADB_HOST
PORT = settings.MARIADB_PORT
DATABASE_NAME = settings.MARIADB_DBNAME

MARIADB_URL = (
    f"mysql+mysql_connector://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE_NAME}"
)

engine = create_engine(MARIADB_URL, echo=settings.DEBUG)
SessionLocal = Session(autocommit=False, autoflush=False, bind=engine)
