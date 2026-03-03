"""Facade de modelos persistentes da aplicacao."""

from src.avisos.models import (
    Aviso,
    CategoriaAcessoPrivado,
    EscopoGrupos,
    NivelAcesso,
)

__all__ = [
    "Aviso",
    "CategoriaAcessoPrivado",
    "EscopoGrupos",
    "NivelAcesso",
]
