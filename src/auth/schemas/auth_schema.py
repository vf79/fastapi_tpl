"""Schemas pydantic do modulo auth."""

from pydantic import BaseModel, Field, model_validator

from src.auth.models import AuthMode, AuthProvider

PROVIDER_ALIASES = {"keycloack": "keycloak"}


def normalize_provider_name(provider_name: str) -> str:
    """Normaliza nome de provedor, aceitando aliases comuns."""
    return PROVIDER_ALIASES.get(provider_name, provider_name)


class AuthProviderConfigSchema(BaseModel):
    """Configuracao de um provedor de autenticacao."""

    provider: AuthProvider
    enabled: bool = False
    mode: AuthMode
    client_id: str | None = None
    client_secret: str | None = None
    authorization_url: str | None = None
    token_url: str | None = None
    redirect_uri: str | None = None
    scopes: list[str] = Field(default_factory=list)
    tenant: str | None = None
    server_url: str | None = None
    realm: str | None = None
    ldap_uri: str | None = None
    base_dn: str | None = None
    bind_dn: str | None = None
    bind_password: str | None = None
    users: dict[str, str] = Field(default_factory=dict)


class AuthProviderPublicConfigSchema(BaseModel):
    """Configuracao publica de provedor (sem segredos)."""

    provider: AuthProvider
    enabled: bool
    mode: AuthMode
    client_id: str | None = None
    authorization_url: str | None = None
    token_url: str | None = None
    redirect_uri: str | None = None
    scopes: list[str] = Field(default_factory=list)
    tenant: str | None = None
    server_url: str | None = None
    realm: str | None = None
    ldap_uri: str | None = None
    base_dn: str | None = None
    bind_dn: str | None = None
    local_usernames: list[str] = Field(default_factory=list)


class AuthProvidersResponseSchema(BaseModel):
    """Payload da listagem de provedores."""

    providers: list[AuthProviderPublicConfigSchema]


class AuthLoginRequestSchema(BaseModel):
    """Payload para login com qualquer provedor."""

    provider: AuthProvider
    username: str | None = None
    password: str | None = None
    authorization_code: str | None = None

    @model_validator(mode="before")
    @classmethod
    def normalize_aliases(cls, values):
        """Aceita aliases de nomes de provedores no payload."""
        if isinstance(values, dict) and "provider" in values:
            provider = str(values["provider"])
            values["provider"] = normalize_provider_name(provider)
        return values


class AuthLoginResponseSchema(BaseModel):
    """Payload de sucesso de autenticacao."""

    authenticated: bool
    provider: AuthProvider
    token_type: str = "bearer"
    access_token: str
    detail: str
