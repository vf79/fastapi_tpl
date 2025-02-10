from sqlmodel import Session, create_engine

from permissoes.config import settings

DATABASE_URL = settings.DATABASE_URL
engine = create_engine(DATABASE_URL, echo=settings.DEBUG)


def get_session():
    with Session(engine) as session:
        yield session
