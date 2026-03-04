"""Testes do modulo de avisos."""

import pytest
from fastapi import APIRouter
from httpx import ASGITransport, AsyncClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.avisos import router as avisos_router
from src.database.base import Base
from src.database.session import get_db
from src.default.main import app


@pytest.fixture()
def override_db_dependency():
    """Substitui dependencia de banco por SQLite em memoria."""
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(
        bind=engine,
        autocommit=False,
        autoflush=False,
    )
    Base.metadata.create_all(bind=engine)

    async def _override_get_db():
        session = TestingSessionLocal()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = _override_get_db
    yield
    app.dependency_overrides.pop(get_db, None)
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture(name="async_client")
async def async_client_fixture(override_db_dependency):
    """Cria cliente HTTP assincrono com dependencia de banco sobrescrita."""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
        headers={"Content-Type": "application/json"},
    ) as client:
        yield client


def _aviso_payload():
    return {
        "titulo": "Aviso inicial",
        "data_inicio": "2026-03-03T08:00:00+00:00",
        "data_fim": "2026-03-10T18:00:00+00:00",
        "prioridade": 2,
        "nivel_acesso": "publico",
        "categoria_privada": None,
        "escopo_grupos": None,
        "grupos": None,
    }


def test_avisos_router_is_apirouter():
    """Valida que o router de avisos usa APIRouter."""
    assert isinstance(avisos_router, APIRouter)


async def test_create_and_list_avisos(async_client):
    """Valida criacao e listagem de avisos."""
    create_response = await async_client.post(
        "/avisos/", json=_aviso_payload()
    )

    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"] == 1
    assert created["titulo"] == "Aviso inicial"

    list_response = await async_client.get("/avisos/")

    assert list_response.status_code == 200
    assert len(list_response.json()["avisos"]) == 1


async def test_get_aviso_by_id(async_client):
    """Valida consulta de aviso por id."""
    await async_client.post("/avisos/", json=_aviso_payload())

    response = await async_client.get("/avisos/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


async def test_put_replace_aviso(async_client):
    """Valida atualizacao completa de aviso com PUT."""
    await async_client.post("/avisos/", json=_aviso_payload())
    update_payload = {
        "titulo": "Aviso atualizado",
        "data_inicio": "2026-03-04T08:00:00+00:00",
        "data_fim": "2026-03-20T18:00:00+00:00",
        "prioridade": 4,
        "nivel_acesso": "privado",
        "categoria_privada": "administrativo",
        "escopo_grupos": "grupos",
        "grupos": ["financeiro", "rh"],
    }

    response = await async_client.put("/avisos/1", json=update_payload)

    assert response.status_code == 200
    assert response.json()["titulo"] == "Aviso atualizado"
    assert response.json()["prioridade"] == 4
    assert response.json()["nivel_acesso"] == "privado"


async def test_patch_edit_aviso(async_client):
    """Valida atualizacao parcial de aviso com PATCH."""
    await async_client.post("/avisos/", json=_aviso_payload())

    response = await async_client.patch("/avisos/1", json={"prioridade": 3})

    assert response.status_code == 200
    assert response.json()["prioridade"] == 3


async def test_delete_aviso(async_client):
    """Valida remocao de aviso."""
    await async_client.post("/avisos/", json=_aviso_payload())

    delete_response = await async_client.delete("/avisos/1")
    get_response = await async_client.get("/avisos/1")

    assert delete_response.status_code == 204
    assert get_response.status_code == 404


async def test_not_found_routes(async_client):
    """Valida retornos 404 para ids inexistentes."""
    patch_response = await async_client.patch(
        "/avisos/999", json={"titulo": "x"}
    )
    put_response = await async_client.put("/avisos/999", json=_aviso_payload())
    delete_response = await async_client.delete("/avisos/999")

    assert patch_response.status_code == 404
    assert put_response.status_code == 404
    assert delete_response.status_code == 404
