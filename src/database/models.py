"""Facade de modelos persistentes da aplicacao."""

from src.avisos.models import (
    Aviso,
    CategoriaAcessoPrivado,
    EscopoGrupos,
    NivelAcesso,
)
from src.tarefas.models import (
    EscopoPrivacidadeTarefa,
    PrioridadeTarefa,
    Tarefa,
    TipoTarefa,
    VisibilidadeTarefa,
)

__all__ = [
    "Aviso",
    "CategoriaAcessoPrivado",
    "EscopoGrupos",
    "NivelAcesso",
    "Tarefa",
    "TipoTarefa",
    "PrioridadeTarefa",
    "VisibilidadeTarefa",
    "EscopoPrivacidadeTarefa",
]
