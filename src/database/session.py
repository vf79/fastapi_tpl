"""Gerenciamento de engine e sessoes SQLAlchemy."""

from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from src.core.config import get_database_url, get_settings


def _get_echo_value(settings) -> bool:
    value = settings.get("database.echo", None)
    if value is not None:
        return bool(value)

    database_settings = settings.get("database", {})
    if isinstance(database_settings, dict):
        return bool(database_settings.get("echo", False))

    return False


@lru_cache
def get_engine():
    """Cria engine SQLAlchemy com base nas configuracoes ativas."""
    settings = get_settings()
    database_url = get_database_url(settings)
    echo = _get_echo_value(settings)

    return create_engine(database_url, echo=echo, pool_pre_ping=True)


@lru_cache
def get_session_local():
    """Retorna factory de sessoes para o banco configurado."""
    return sessionmaker(
        bind=get_engine(),
        autocommit=False,
        autoflush=False,
        class_=Session,
    )


def get_db():
    """Fornece sessao transiente para injecao de dependencia no FastAPI."""
    session = get_session_local()()
    try:
        yield session
    finally:
        session.close()
