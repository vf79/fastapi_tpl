"""Testes do modulo de tarefas."""

import pytest
from fastapi import APIRouter
from httpx import ASGITransport, AsyncClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.database.base import Base
from src.database.session import get_db
from src.default.main import app
from src.tarefas import router as tarefas_router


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


def _tarefa_publica_payload():
    return {
        "titulo": "Planejar sprint",
        "descricao": "Definir backlog da semana",
        "tipo": "equipe",
        "prioridade": "alta",
        "visibilidade": "publica",
        "escopo_privacidade": None,
        "criador_id": "user-1",
        "grupo_nome": None,
    }


def _tarefa_privada_criador_payload():
    return {
        "titulo": "Revisar despesas",
        "descricao": "Conferencia mensal",
        "tipo": "pessoal",
        "prioridade": "media",
        "visibilidade": "privada",
        "escopo_privacidade": "criador",
        "criador_id": "user-1",
        "grupo_nome": None,
    }


def _tarefa_privada_grupo_payload():
    return {
        "titulo": "Atualizar processo financeiro",
        "descricao": "Ajustar politicas internas",
        "tipo": "equipe",
        "prioridade": "critica",
        "visibilidade": "privada",
        "escopo_privacidade": "grupo",
        "criador_id": "user-2",
        "grupo_nome": "financeiro",
    }


def test_tarefas_router_is_apirouter():
    """Valida que o router de tarefas usa APIRouter."""
    assert isinstance(tarefas_router, APIRouter)


async def test_create_and_list_tarefas(async_client):
    """Valida criacao e listagem de tarefas publicas."""
    create_response = await async_client.post(
        "/tarefas/", json=_tarefa_publica_payload()
    )

    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"] == 1
    assert created["titulo"] == "Planejar sprint"
    assert created["prioridade"] == "alta"

    list_response = await async_client.get("/tarefas/")
    assert list_response.status_code == 200
    assert len(list_response.json()["tarefas"]) == 1


async def test_get_tarefa_by_id(async_client):
    """Valida consulta de tarefa por id."""
    await async_client.post("/tarefas/", json=_tarefa_publica_payload())

    response = await async_client.get("/tarefas/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


async def test_put_replace_tarefa(async_client):
    """Valida atualizacao completa de tarefa com PUT."""
    await async_client.post("/tarefas/", json=_tarefa_publica_payload())
    update_payload = {
        "titulo": "Planejar release",
        "descricao": "Revisar requisitos finais",
        "tipo": "equipe",
        "prioridade": "critica",
        "visibilidade": "privada",
        "escopo_privacidade": "grupo",
        "criador_id": "user-1",
        "grupo_nome": "produto",
    }

    response = await async_client.put("/tarefas/1", json=update_payload)

    assert response.status_code == 200
    assert response.json()["titulo"] == "Planejar release"
    assert response.json()["prioridade"] == "critica"
    assert response.json()["visibilidade"] == "privada"


async def test_patch_edit_tarefa(async_client):
    """Valida atualizacao parcial de tarefa com PATCH."""
    await async_client.post("/tarefas/", json=_tarefa_publica_payload())

    response = await async_client.patch(
        "/tarefas/1", json={"prioridade": "baixa", "tipo": "pessoal"}
    )

    assert response.status_code == 200
    assert response.json()["prioridade"] == "baixa"
    assert response.json()["tipo"] == "pessoal"


async def test_patch_concluir_tarefa(async_client):
    """Valida conclusao de tarefa."""
    await async_client.post("/tarefas/", json=_tarefa_publica_payload())

    response = await async_client.patch(
        "/tarefas/1/concluir", json={"concluida": True}
    )

    assert response.status_code == 200
    assert response.json()["concluida"] is True


async def test_delete_tarefa(async_client):
    """Valida remocao de tarefa."""
    await async_client.post("/tarefas/", json=_tarefa_publica_payload())

    delete_response = await async_client.delete("/tarefas/1")
    get_response = await async_client.get("/tarefas/1")

    assert delete_response.status_code == 204
    assert get_response.status_code == 404


async def test_visibilidade_privada_por_criador(async_client):
    """Valida acesso privado restrito ao criador."""
    await async_client.post("/tarefas/", json=_tarefa_privada_criador_payload())

    denied = await async_client.get("/tarefas/1?solicitante_id=user-2")
    allowed = await async_client.get("/tarefas/1?solicitante_id=user-1")

    assert denied.status_code == 404
    assert allowed.status_code == 200


async def test_visibilidade_privada_por_grupo(async_client):
    """Valida acesso privado restrito ao grupo."""
    await async_client.post("/tarefas/", json=_tarefa_privada_grupo_payload())

    denied = await async_client.get(
        "/tarefas/1?solicitante_id=user-9&grupo_nome=marketing"
    )
    allowed = await async_client.get(
        "/tarefas/1?solicitante_id=user-9&grupo_nome=financeiro"
    )

    assert denied.status_code == 404
    assert allowed.status_code == 200


async def test_lista_apenas_tarefas_visiveis(async_client):
    """Valida filtro de listagem por visibilidade."""
    await async_client.post("/tarefas/", json=_tarefa_publica_payload())
    await async_client.post("/tarefas/", json=_tarefa_privada_criador_payload())
    await async_client.post("/tarefas/", json=_tarefa_privada_grupo_payload())

    anon_response = await async_client.get("/tarefas/")
    criador_response = await async_client.get(
        "/tarefas/?solicitante_id=user-1"
    )
    grupo_response = await async_client.get(
        "/tarefas/?solicitante_id=user-3&grupo_nome=financeiro"
    )

    assert len(anon_response.json()["tarefas"]) == 1
    assert len(criador_response.json()["tarefas"]) == 2
    assert len(grupo_response.json()["tarefas"]) == 2


async def test_regras_invalidas_de_visibilidade(async_client):
    """Valida rejeicao para combinacoes invalidas de visibilidade."""
    invalid_public_payload = _tarefa_publica_payload()
    invalid_public_payload["escopo_privacidade"] = "criador"

    response = await async_client.post("/tarefas/", json=invalid_public_payload)
    assert response.status_code == 422


async def test_not_found_routes(async_client):
    """Valida retornos 404 para ids inexistentes."""
    patch_response = await async_client.patch(
        "/tarefas/999", json={"titulo": "x"}
    )
    put_response = await async_client.put(
        "/tarefas/999", json=_tarefa_publica_payload()
    )
    delete_response = await async_client.delete("/tarefas/999")
    conclude_response = await async_client.patch(
        "/tarefas/999/concluir", json={"concluida": True}
    )

    assert patch_response.status_code == 404
    assert put_response.status_code == 404
    assert delete_response.status_code == 404
    assert conclude_response.status_code == 404
