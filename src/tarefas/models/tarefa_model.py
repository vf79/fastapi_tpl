"""Entidades de dominio para o modulo tarefas."""

from dataclasses import dataclass


@dataclass(frozen=True)
class TaskMessage:
    """Representa uma tarefa informativa da API."""

    content: str
