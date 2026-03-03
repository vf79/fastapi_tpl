"""Servicos de negocio do modulo default."""

from src.default.services.default_service import (
    get_internal_error_detail,
    get_root_response,
)

__all__ = ["get_internal_error_detail", "get_root_response"]
