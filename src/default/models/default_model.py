"""Entidades de dominio para o modulo default."""

from dataclasses import dataclass


@dataclass(frozen=True)
class DefaultMessage:
    """Representa uma mensagem simples da aplicacao."""

    content: str
