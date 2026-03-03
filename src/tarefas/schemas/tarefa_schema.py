"""Schemas pydantic do modulo tarefas."""

from pydantic import BaseModel


class TarefasResponseSchema(BaseModel):
    """Payload da rota de listagem de tarefas."""

    tarefas: list[str]
