"""Schemas de entrada e saida do modulo auth."""

from src.auth.schemas.auth_schema import AuthLoginRequestSchema
from src.auth.schemas.auth_schema import AuthLoginResponseSchema
from src.auth.schemas.auth_schema import AuthProviderConfigSchema
from src.auth.schemas.auth_schema import AuthProviderPublicConfigSchema
from src.auth.schemas.auth_schema import AuthProvidersResponseSchema
from src.auth.schemas.auth_schema import normalize_provider_name

__all__ = [
    "AuthProviderConfigSchema",
    "AuthProviderPublicConfigSchema",
    "AuthProvidersResponseSchema",
    "AuthLoginRequestSchema",
    "AuthLoginResponseSchema",
    "normalize_provider_name",
]
