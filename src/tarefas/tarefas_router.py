"""Rotas HTTP do modulo de tarefas."""

from fastapi import APIRouter

from src.tarefas.schemas import TarefasResponseSchema
from src.tarefas.services import list_default_tasks

router = APIRouter(prefix="/tarefas", tags=["tarefas"])


@router.get("/", response_model=TarefasResponseSchema)
async def read_tarefas() -> TarefasResponseSchema:
    """Retorna a lista de tarefas padrao da API."""
    return list_default_tasks()
