"""Testes do modulo de auth."""

from fastapi import APIRouter
from fastapi import HTTPException

from src.auth import router as auth_router


def test_auth_router_is_apirouter():
    """Valida que o router de auth usa APIRouter."""
    assert isinstance(auth_router, APIRouter)


async def test_list_auth_providers(async_client):
    """Valida listagem de provedores de autenticacao."""
    response = await async_client.get("/auth/providers")

    assert response.status_code == 200
    payload = response.json()
    providers = {item["provider"] for item in payload["providers"]}
    assert providers == {
        "local",
        "gmail",
        "yahoo",
        "microsoft",
        "keycloak",
        "ldap",
    }


async def test_get_auth_provider_with_alias(async_client):
    """Valida alias keycloack para keycloak."""
    response = await async_client.get("/auth/providers/keycloack")

    assert response.status_code == 200
    assert response.json()["provider"] == "keycloak"


async def test_local_login_success(async_client, monkeypatch):
    """Valida login local com credenciais corretas."""
    monkeypatch.setattr(
        "src.auth.services.auth_service.get_auth_config",
        lambda: {
            "providers": {
                "local": {
                    "enabled": True,
                    "mode": "local",
                    "users": {"admin": "123456"},
                }
            }
        },
    )

    response = await async_client.post(
        "/auth/login",
        json={
            "provider": "local",
            "username": "admin",
            "password": "123456",
        },
    )

    assert response.status_code == 200
    assert response.json()["authenticated"] is True
    assert response.json()["provider"] == "local"


async def test_local_login_invalid_credentials(async_client, monkeypatch):
    """Valida rejeicao para credenciais locais invalidas."""
    monkeypatch.setattr(
        "src.auth.services.auth_service.get_auth_config",
        lambda: {
            "providers": {
                "local": {
                    "enabled": True,
                    "mode": "local",
                    "users": {"admin": "123456"},
                }
            }
        },
    )

    response = await async_client.post(
        "/auth/login",
        json={
            "provider": "local",
            "username": "admin",
            "password": "senha_errada",
        },
    )

    assert response.status_code == 401
    assert response.json() == {"detail": "Credenciais invalidas."}


async def test_external_oauth_login_success(async_client, monkeypatch):
    """Valida login externo com authorization_code."""
    monkeypatch.setattr(
        "src.auth.services.auth_service.get_auth_config",
        lambda: {
            "providers": {
                "gmail": {
                    "enabled": True,
                    "mode": "oauth2",
                }
            }
        },
    )

    response = await async_client.post(
        "/auth/login",
        json={"provider": "gmail", "authorization_code": "abc123"},
    )

    assert response.status_code == 200
    assert response.json()["provider"] == "gmail"
    assert response.json()["authenticated"] is True


async def test_ldap_login_success(async_client, monkeypatch):
    """Valida login LDAP com username e password."""
    monkeypatch.setattr(
        "src.auth.services.auth_service.get_auth_config",
        lambda: {
            "providers": {
                "ldap": {
                    "enabled": True,
                    "mode": "ldap",
                    "ldap_uri": "ldap://ldap.exemplo.local:389",
                    "base_dn": "ou=people,dc=example,dc=org",
                }
            }
        },
    )
    monkeypatch.setattr(
        "src.auth.services.auth_service._ldap_authenticate",
        lambda *_args, **_kwargs: None,
    )

    response = await async_client.post(
        "/auth/login",
        json={
            "provider": "ldap",
            "username": "user-ldap",
            "password": "secret",
        },
    )

    assert response.status_code == 200
    assert response.json()["provider"] == "ldap"
    assert response.json()["authenticated"] is True


async def test_ldap_login_invalid_credentials(async_client, monkeypatch):
    """Valida retorno 401 quando credenciais LDAP sao invalidas."""
    monkeypatch.setattr(
        "src.auth.services.auth_service.get_auth_config",
        lambda: {
            "providers": {
                "ldap": {
                    "enabled": True,
                    "mode": "ldap",
                    "ldap_uri": "ldap://ldap.exemplo.local:389",
                    "base_dn": "ou=people,dc=example,dc=org",
                }
            }
        },
    )

    def fake_ldap_authenticate(*_args, **_kwargs):
        raise HTTPException(status_code=401, detail="Credenciais invalidas.")

    monkeypatch.setattr(
        "src.auth.services.auth_service._ldap_authenticate",
        fake_ldap_authenticate,
    )

    response = await async_client.post(
        "/auth/login",
        json={
            "provider": "ldap",
            "username": "user-ldap",
            "password": "senha-invalida",
        },
    )

    assert response.status_code == 401
    assert response.json() == {"detail": "Credenciais invalidas."}


async def test_provider_disabled(async_client, monkeypatch):
    """Valida erro ao usar provedor desabilitado."""
    monkeypatch.setattr(
        "src.auth.services.auth_service.get_auth_config",
        lambda: {"providers": {"microsoft": {"enabled": False}}},
    )

    response = await async_client.post(
        "/auth/login",
        json={"provider": "microsoft", "authorization_code": "abc"},
    )

    assert response.status_code == 403
    assert response.json() == {"detail": "Provedor de autenticacao desabilitado."}
