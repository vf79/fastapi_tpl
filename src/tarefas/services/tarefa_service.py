"""Regras de negocio do modulo tarefas."""

from src.tarefas.models import TaskMessage
from src.tarefas.schemas import TarefasResponseSchema


def list_default_tasks() -> TarefasResponseSchema:
    """Retorna tarefas padrao da aplicacao."""
    tasks = [
        TaskMessage(content="API no ar"),
        TaskMessage(content="Modulo de tarefas ativo"),
    ]
    return TarefasResponseSchema(tarefas=[task.content for task in tasks])
