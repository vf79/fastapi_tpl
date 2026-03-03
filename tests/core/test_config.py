"""Testes de configuracao com Dynaconf."""

from src.core import config
from src.core.config import (
    build_settings,
    get_auth_config,
    get_database_url,
    get_settings,
)


def test_build_settings_uses_requested_env():
    """Valida que o ambiente solicitado e aplicado no objeto de settings."""
    settings = build_settings("testing")

    assert settings.current_env.lower() == "testing"


def test_get_database_url_uses_explicit_url():
    """Valida que `database.url` tem prioridade quando definido."""
    fake_settings = {"database": {"url": "sqlite+pysqlite:///:memory:"}}

    assert get_database_url(fake_settings) == "sqlite+pysqlite:///:memory:"


def test_get_database_url_builds_postgres_dsn():
    """Valida montagem de DSN Postgres usando parametros isolados."""
    fake_settings = {
        "database": {
            "driver": "postgresql+psycopg",
            "user": "db_user",
            "password": "db_pass",
            "host": "db.local",
            "port": 5432,
            "name": "sample_db",
        }
    }

    database_url = get_database_url(fake_settings)

    assert (
        database_url
        == "postgresql+psycopg://db_user:db_pass@db.local:5432/sample_db"
    )


def test_get_database_url_handles_invalid_database_block():
    """Valida fallback quando `database` nao e um mapeamento."""
    fake_settings = {"database": []}

    assert (
        get_database_url(fake_settings)
        == "postgresql+psycopg://:@localhost:5432/postgres"
    )


def test_get_database_url_with_dynaconf_object():
    """Valida leitura de URL usando objeto Dynaconf real."""
    settings = build_settings("testing")

    assert get_database_url(settings) == "sqlite+pysqlite:///:memory:"


def test_get_auth_config_from_mapping():
    """Valida leitura de auth quando bloco e mapeamento valido."""
    fake_settings = {
        "auth": {"providers": {"local": {"enabled": True, "mode": "local"}}}
    }

    assert get_auth_config(fake_settings) == {
        "providers": {"local": {"enabled": True, "mode": "local"}}
    }


def test_get_auth_config_handles_invalid_block():
    """Valida fallback quando bloco auth nao e mapeamento."""
    fake_settings = {"auth": []}

    assert get_auth_config(fake_settings) == {}


def test_get_settings_uses_cache(monkeypatch):
    """Valida que get_settings reaproveita instancia em cache."""
    get_settings.cache_clear()
    calls = {"count": 0}

    def fake_build_settings():
        calls["count"] += 1
        return {"database": {"url": "sqlite+pysqlite:///:memory:"}}

    monkeypatch.setattr(config, "build_settings", fake_build_settings)

    first = get_settings()
    second = get_settings()

    assert first == second
    assert calls["count"] == 1
    get_settings.cache_clear()
