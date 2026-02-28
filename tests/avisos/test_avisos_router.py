"""Testes do modulo de avisos."""

from fastapi import APIRouter

from src.avisos import router as avisos_router


def test_avisos_router_is_apirouter():
    """Valida que o router de avisos usa APIRouter."""
    assert isinstance(avisos_router, APIRouter)


async def test_avisos_route(async_client):
    """Valida a resposta de sucesso da rota de avisos."""
    response = await async_client.get("/avisos/")

    assert response.status_code == 200
    assert response.json() == {
        "avisos": ["API no ar", "Modulo de avisos ativo"]
    }
