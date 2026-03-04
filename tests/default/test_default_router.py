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


@pytest.mark.esp
async def test_default_aviso_not_found_error(async_client):
    """Valida a rota de erro 404 de avisos."""
    response = await async_client.get("/erros/avisos/nao_encontrado")
    assert response.status_code == 404
    assert response.json() == {"detail": "Aviso nao encontrado."}


@pytest.mark.esp
async def test_default_tarefa_not_found_error(async_client):
    """Valida a rota de erro 404 de tarefas."""
    response = await async_client.get("/erros/tarefas/nao_encontrada")
    assert response.status_code == 404
    assert response.json() == {"detail": "Tarefa nao encontrada."}


@pytest.mark.esp
async def test_default_tarefa_visibility_error(async_client):
    """Valida a rota de erro 422 de regra de tarefa."""
    response = await async_client.get("/erros/tarefas/visibilidade_invalida")
    assert response.status_code == 422
    assert response.json() == {
        "detail": "Tarefa publica nao aceita escopo_privacidade nem grupo_nome."
    }


@pytest.mark.esp
async def test_default_payload_validation_error(async_client):
    """Valida a rota de erro 422 de validacao de payload."""
    response = await async_client.get("/erros/validacao/payload_invalido")
    assert response.status_code == 422
    assert response.json() == {
        "detail": [
            {
                "type": "missing",
                "loc": ["body", "titulo"],
                "msg": "Field required",
                "input": {},
            }
        ]
    }
