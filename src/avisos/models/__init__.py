"""Modelos de dominio e persistencia do modulo avisos."""

from src.avisos.models.aviso_model import (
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
