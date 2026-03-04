"""Testes de sessao e engine SQLAlchemy."""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from src.database import session as db_session


def test_get_echo_value_prefers_direct_flag():
    """Valida caminho com chave direta `database.echo`."""
    settings = {"database.echo": True}

    assert db_session._get_echo_value(settings) is True


def test_get_echo_value_returns_false_for_invalid_database_block():
    """Valida fallback quando bloco `database` nao e um dicionario."""
    settings = {"database": []}

    assert db_session._get_echo_value(settings) is False


def test_get_engine_uses_settings(monkeypatch):
    """Valida que a engine respeita URL e flag de log do settings."""
    db_session.get_engine.cache_clear()

    monkeypatch.setattr(
        db_session, "get_settings", lambda: {"database": {"echo": True}}
    )
    monkeypatch.setattr(
        db_session,
        "get_database_url",
        lambda settings: "sqlite+pysqlite:///:memory:",
    )

    engine = db_session.get_engine()

    assert str(engine.url) == "sqlite+pysqlite:///:memory:"
    assert engine.echo is True


def test_get_session_local_returns_session_factory(monkeypatch):
    """Valida que a factory de sessao produz instancias de Session."""
    db_session.get_engine.cache_clear()
    db_session.get_session_local.cache_clear()
    monkeypatch.setattr(
        db_session,
        "get_engine",
        lambda: create_engine("sqlite+pysqlite:///:memory:"),
    )

    factory = db_session.get_session_local()
    session = factory()

    assert isinstance(session, Session)
    session.close()


def test_get_db_yields_and_closes_session(monkeypatch):
    """Valida ciclo de vida da sessao criada por `get_db`."""

    class DummySession:
        """Sessao fake para validar fechamento."""

        def __init__(self):
            self.closed = False

        def close(self):
            self.closed = True

    dummy_session = DummySession()
    monkeypatch.setattr(
        db_session,
        "get_session_local",
        lambda: lambda: dummy_session,
    )

    generator = db_session.get_db()
    yielded = next(generator)

    assert yielded is dummy_session

    with pytest.raises(StopIteration):
        next(generator)

    assert dummy_session.closed is True
