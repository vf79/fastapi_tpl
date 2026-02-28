"""Testes do modulo padrao."""

import pytest
from fastapi import APIRouter

from src.default import router as default_router


@pytest.mark.esp
def test_default_router_is_apirouter():
    """Valida que o router padrao usa APIRouter."""
    assert isinstance(default_router, APIRouter)


@pytest.mark.esp
async def test_default_root_route(async_client):
    """Valida a resposta de sucesso da rota raiz."""
    response = await async_client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Executando via APIRouter!"}


@pytest.mark.esp
async def test_default_negative_route(async_client):
    """Valida o retorno 404 para rota inexistente."""
    response = await async_client.get("/nonexistent")

    assert response.status_code == 404
    assert response.json() == {"detail": "Not Found"}


@pytest.mark.esp
async def test_root_negative_internal_server_error(async_client):
    """Valida a resposta da rota que simula erro interno."""
    response = await async_client.get("/erro_interno")
    assert response.status_code == 500
    assert response.json() == {
        "detail": "Erro no servidor, contate o administrador do serviço."
    }
