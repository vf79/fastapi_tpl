"""Rotas HTTP do modulo de tarefas."""

from fastapi import APIRouter

router = APIRouter(prefix="/tarefas", tags=["tarefas"])


@router.get("/")
async def read_tarefas():
    """Retorna a lista de tarefas padrao da API."""
    return {"tarefas": ["API no ar", "Modulo de tarefas ativo"]}
