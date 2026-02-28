"""Testes do modulo de tarefas."""

from fastapi import APIRouter

from src.tarefas import router as tarefas_router


def test_tarefas_router_is_apirouter():
    """Valida que o router de tarefas usa APIRouter."""
    assert isinstance(tarefas_router, APIRouter)


async def test_tarefas_route(async_client):
    """Valida a resposta de sucesso da rota de tarefas."""
    response = await async_client.get("/tarefas/")

    assert response.status_code == 200
    assert response.json() == {
        "tarefas": ["API no ar", "Modulo de tarefas ativo"]
    }
