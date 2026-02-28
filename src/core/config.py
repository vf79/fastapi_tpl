"""Carrega configuracoes da aplicacao via Dynaconf."""

from collections.abc import Mapping
from functools import lru_cache
from urllib.parse import quote_plus

from dynaconf import Dynaconf


def _mapping_get(source: Mapping, key: str, default=None):
    current = source
    for part in key.split("."):
        if not isinstance(current, Mapping) or part not in current:
            return default
        current = current[part]
    return current


def _get_value(source, key: str, default=None):
    if isinstance(source, Mapping):
        return _mapping_get(source, key, default)
    return source.get(key, default=default)


def build_settings(env: str | None = None) -> Dynaconf:
    """Cria objeto de configuracao com suporte a ambientes."""
    settings = Dynaconf(
        settings_files=["settings.toml", ".secrets.toml"],
        envvar_prefix="FASTAPI_TPL",
        environments=True,
        load_dotenv=True,
    )
    if env:
        settings.setenv(env)
    return settings


@lru_cache
def get_settings() -> Dynaconf:
    """Retorna configuracoes em cache para evitar recarga repetida."""
    return build_settings()


def get_database_url(settings_obj=None) -> str:
    """Retorna URL do banco preferindo `database.url` se definida."""
    current_settings = settings_obj or get_settings()

    explicit_url = _get_value(current_settings, "database.url")
    if explicit_url:
        return explicit_url

    driver = _get_value(
        current_settings, "database.driver", "postgresql+psycopg"
    )
    user = quote_plus(str(_get_value(current_settings, "database.user", "")))
    password = quote_plus(
        str(_get_value(current_settings, "database.password", ""))
    )
    host = _get_value(current_settings, "database.host", "localhost")
    port = _get_value(current_settings, "database.port", 5432)
    database_name = _get_value(current_settings, "database.name", "postgres")

    return (
        f"{driver}://{user}:{password}@{host}:{port}/{database_name}"
    )
