import pytest
from httpx import AsyncClient
from permissoes.app import app


@pytest.mark.asyncio
@pytest.mark.esp
@pytest.mark.unit
async def test_root_positive(async_client):
    # Teste positivo para a rota principal
    response = await async_client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Bem-vindo ao Sistema de Gerenciamento de Permissões"}


@pytest.mark.asyncio
@pytest.mark.esp
@pytest.mark.unit
async def test_root_negative_not_found(async_client):
    # Testes negativos para a rota principal
    response = await async_client.get("/rota_inexistente")
    assert response.status_code == 404


@pytest.mark.asyncio
@pytest.mark.esp
@pytest.mark.unit
async def test_root_negative_internal_server_error(async_client):
    # Simulacao de um erro interno no aplicativo.
    response = await async_client.get("/erro_interno")
    assert response.status_code == 500
