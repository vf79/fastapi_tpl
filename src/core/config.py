"""Carrega configuracoes da aplicacao via Dynaconf."""

from collections.abc import Mapping
from functools import lru_cache
from urllib.parse import quote_plus

from dynaconf import Dynaconf

SETTINGS_FILES = [
    "settings.toml",
    "settings.database.toml",
    ".secrets.toml",
    ".secrets.database.toml",
]


def _get_database_config(source) -> Mapping:
    if isinstance(source, Mapping):
        database = source.get("database", {})
    else:
        database = source.get("database", default={})

    if isinstance(database, Mapping):
        return database
    return {}


def _get_auth_config(source) -> Mapping:
    if isinstance(source, Mapping):
        auth = source.get("auth", {})
    else:
        auth = source.get("auth", default={})

    if isinstance(auth, Mapping):
        return auth
    return {}


def build_settings(env: str | None = None) -> Dynaconf:
    """Cria objeto de configuracao com suporte a ambientes."""
    settings = Dynaconf(
        settings_files=SETTINGS_FILES,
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
    database_config = _get_database_config(current_settings)

    explicit_url = database_config.get("url")
    if explicit_url:
        return str(explicit_url)

    driver = database_config.get("driver", "postgresql+psycopg")
    user = quote_plus(str(database_config.get("user", "")))
    password = quote_plus(str(database_config.get("password", "")))
    host = database_config.get("host", "localhost")
    port = database_config.get("port", 5432)
    database_name = database_config.get("name", "postgres")

    return f"{driver}://{user}:{password}@{host}:{port}/{database_name}"


def get_auth_config(settings_obj=None) -> Mapping:
    """Retorna bloco de configuracao de autenticacao."""
    current_settings = settings_obj or get_settings()
    return _get_auth_config(current_settings)
