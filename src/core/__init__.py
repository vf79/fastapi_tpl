"""Modulo central com configuracoes compartilhadas."""

from src.core.config import (
    build_settings,
    get_auth_config,
    get_database_url,
    get_settings,
)

__all__ = [
    "build_settings",
    "get_settings",
    "get_database_url",
    "get_auth_config",
]
