"""Regras de negocio do modulo auth."""

from fastapi import HTTPException, status

from src.auth.models import AuthMode, AuthProvider
from src.auth.schemas import AuthLoginRequestSchema
from src.auth.schemas import AuthLoginResponseSchema
from src.auth.schemas import AuthProviderConfigSchema
from src.auth.schemas import AuthProviderPublicConfigSchema
from src.auth.schemas import normalize_provider_name
from src.core.config import get_auth_config


DEFAULT_AUTH_CONFIG: dict[str, dict] = {
    "local": {
        "enabled": True,
        "mode": "local",
        "users": {},
    },
    "gmail": {
        "enabled": False,
        "mode": "oauth2",
        "authorization_url": "https://accounts.google.com/o/oauth2/v2/auth",
        "token_url": "https://oauth2.googleapis.com/token",
        "scopes": ["openid", "email", "profile"],
    },
    "yahoo": {
        "enabled": False,
        "mode": "oauth2",
        "authorization_url": "https://api.login.yahoo.com/oauth2/request_auth",
        "token_url": "https://api.login.yahoo.com/oauth2/get_token",
        "scopes": ["openid", "profile", "email"],
    },
    "microsoft": {
        "enabled": False,
        "mode": "oauth2",
        "authorization_url": (
            "https://login.microsoftonline.com/common/oauth2/v2.0/authorize"
        ),
        "token_url": "https://login.microsoftonline.com/common/oauth2/v2.0/token",
        "scopes": ["openid", "profile", "email"],
    },
    "keycloak": {
        "enabled": False,
        "mode": "openid_connect",
        "server_url": "http://localhost:8080",
        "realm": "master",
        "scopes": ["openid", "profile", "email"],
    },
    "ldap": {
        "enabled": False,
        "mode": "ldap",
        "ldap_uri": "ldap://localhost:389",
        "base_dn": "dc=example,dc=org",
    },
}

SUPPORTED_PROVIDERS = tuple(item.value for item in AuthProvider)


def _build_provider_config(
    provider: AuthProvider, provider_settings: dict | None
) -> AuthProviderConfigSchema:
    base_settings = dict(DEFAULT_AUTH_CONFIG[provider.value])
    incoming_settings = provider_settings or {}
    base_settings.update(incoming_settings)
    return AuthProviderConfigSchema(provider=provider, **base_settings)


def list_provider_configs() -> list[AuthProviderConfigSchema]:
    """Retorna configuracoes efetivas de todos os provedores."""
    config = get_auth_config()
    providers_config = config.get("providers", {})
    providers_config = {
        normalize_provider_name(str(key)): value
        for key, value in providers_config.items()
    }
    result = []
    for provider in AuthProvider:
        item = _build_provider_config(provider, providers_config.get(provider.value))
        result.append(item)
    return result


def get_provider_config(provider_name: str) -> AuthProviderConfigSchema:
    """Retorna configuracao efetiva de um provedor."""
    normalized = normalize_provider_name(provider_name)
    try:
        provider = AuthProvider(normalized)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Provedor de autenticacao nao suportado.",
        ) from error

    for item in list_provider_configs():
        if item.provider == provider:
            return item

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Provedor de autenticacao nao encontrado.",
    )


def to_public_provider_config(
    provider_config: AuthProviderConfigSchema,
) -> AuthProviderPublicConfigSchema:
    """Remove segredos do payload de configuracao."""
    return AuthProviderPublicConfigSchema(
        provider=provider_config.provider,
        enabled=provider_config.enabled,
        mode=provider_config.mode,
        client_id=provider_config.client_id,
        authorization_url=provider_config.authorization_url,
        token_url=provider_config.token_url,
        redirect_uri=provider_config.redirect_uri,
        scopes=provider_config.scopes,
        tenant=provider_config.tenant,
        server_url=provider_config.server_url,
        realm=provider_config.realm,
        ldap_uri=provider_config.ldap_uri,
        base_dn=provider_config.base_dn,
        bind_dn=provider_config.bind_dn,
        local_usernames=sorted(provider_config.users.keys()),
    )


def login_with_provider(payload: AuthLoginRequestSchema) -> AuthLoginResponseSchema:
    """Executa autenticacao conforme o provedor configurado."""
    provider_config = get_provider_config(payload.provider.value)
    if not provider_config.enabled:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Provedor de autenticacao desabilitado.",
        )

    if provider_config.mode == AuthMode.LOCAL:
        return _authenticate_local(payload, provider_config)

    if provider_config.mode == AuthMode.LDAP:
        return _authenticate_ldap(payload, provider_config)

    return _authenticate_oauth(payload, provider_config.provider)


def _authenticate_local(
    payload: AuthLoginRequestSchema, provider_config: AuthProviderConfigSchema
) -> AuthLoginResponseSchema:
    if not payload.username or not payload.password:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Username e password sao obrigatorios para login local.",
        )

    registered_password = provider_config.users.get(payload.username)
    if registered_password is None or registered_password != payload.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais invalidas.",
        )

    token = f"local-token-{payload.username}"
    return AuthLoginResponseSchema(
        authenticated=True,
        provider=AuthProvider.LOCAL,
        access_token=token,
        detail="Autenticacao local concluida.",
    )


def _authenticate_ldap(
    payload: AuthLoginRequestSchema, provider_config: AuthProviderConfigSchema
) -> AuthLoginResponseSchema:
    if not payload.username or not payload.password:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Username e password sao obrigatorios para login LDAP.",
        )

    _ldap_authenticate(provider_config, payload.username, payload.password)

    token = f"ldap-token-{payload.username}"
    return AuthLoginResponseSchema(
        authenticated=True,
        provider=AuthProvider.LDAP,
        access_token=token,
        detail="Autenticacao LDAP concluida.",
    )


def _ldap_authenticate(
    provider_config: AuthProviderConfigSchema, username: str, password: str
) -> None:
    ldap_uri = provider_config.ldap_uri
    base_dn = provider_config.base_dn
    if not ldap_uri or not base_dn:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Configuracao LDAP incompleta.",
        )

    try:
        from ldap3 import Connection, Server
        from ldap3.core.exceptions import LDAPBindError
        from ldap3.core.exceptions import LDAPException
        from ldap3.core.exceptions import LDAPSocketOpenError
        from ldap3.utils.conv import escape_filter_chars
    except ImportError as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Dependencia ldap3 nao instalada no fastapi_tpl.",
        ) from error

    server = Server(host=ldap_uri)
    user_dn = f"uid={username},{base_dn}"

    bind_dn = provider_config.bind_dn
    bind_password = provider_config.bind_password
    if bind_dn and bind_password:
        try:
            with Connection(
                server,
                user=bind_dn,
                password=bind_password,
                auto_bind=True,
            ) as service_conn:
                service_conn.search(
                    search_base=base_dn,
                    search_filter=f"(uid={escape_filter_chars(username)})",
                    attributes=["dn"],
                )
                if not service_conn.entries:
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="Credenciais invalidas.",
                    )
                user_dn = str(service_conn.entries[0].entry_dn)
        except LDAPBindError as error:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Falha ao autenticar bind tecnico do LDAP.",
            ) from error
        except LDAPSocketOpenError as error:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Nao foi possivel conectar ao servidor LDAP.",
            ) from error
        except LDAPException as error:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Falha ao consultar usuario no LDAP.",
            ) from error

    try:
        with Connection(
            server,
            user=user_dn,
            password=password,
            auto_bind=True,
        ):
            return
    except LDAPBindError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais invalidas.",
        ) from error
    except LDAPSocketOpenError as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Nao foi possivel conectar ao servidor LDAP.",
        ) from error
    except LDAPException as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro inesperado na autenticacao LDAP.",
        ) from error


def _authenticate_oauth(
    payload: AuthLoginRequestSchema, provider: AuthProvider
) -> AuthLoginResponseSchema:
    if not payload.authorization_code:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="authorization_code e obrigatorio para login externo.",
        )

    token = f"{provider.value}-token-{payload.authorization_code}"
    return AuthLoginResponseSchema(
        authenticated=True,
        provider=provider,
        access_token=token,
        detail=f"Autenticacao com {provider.value} concluida.",
    )
