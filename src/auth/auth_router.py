"""Rotas HTTP do modulo de autenticacao."""

from fastapi import APIRouter

from src.auth.schemas import AuthLoginRequestSchema
from src.auth.schemas import AuthLoginResponseSchema
from src.auth.schemas import AuthProviderPublicConfigSchema
from src.auth.schemas import AuthProvidersResponseSchema
from src.auth.services import get_provider_config, list_provider_configs
from src.auth.services import login_with_provider, to_public_provider_config

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/providers", response_model=AuthProvidersResponseSchema)
async def read_auth_providers() -> AuthProvidersResponseSchema:
    """Lista as configuracoes de provedores sem segredos."""
    providers = [
        to_public_provider_config(item) for item in list_provider_configs()
    ]
    return AuthProvidersResponseSchema(providers=providers)


@router.get(
    "/providers/{provider_name}",
    response_model=AuthProviderPublicConfigSchema,
)
async def read_auth_provider(
    provider_name: str,
) -> AuthProviderPublicConfigSchema:
    """Retorna a configuracao de um provedor sem campos sensiveis."""
    provider_config = get_provider_config(provider_name)
    return to_public_provider_config(provider_config)


@router.post("/login", response_model=AuthLoginResponseSchema)
async def login(payload: AuthLoginRequestSchema) -> AuthLoginResponseSchema:
    """Autentica usuario usando o provedor selecionado."""
    return login_with_provider(payload)
