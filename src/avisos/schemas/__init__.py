"""Schemas de entrada e saida do modulo avisos."""

from src.avisos.schemas.aviso_schema import AvisoCreateSchema
from src.avisos.schemas.aviso_schema import AvisoResponseSchema
from src.avisos.schemas.aviso_schema import AvisoUpdateSchema
from src.avisos.schemas.aviso_schema import AvisosResponseSchema

__all__ = [
    "AvisoCreateSchema",
    "AvisoResponseSchema",
    "AvisoUpdateSchema",
    "AvisosResponseSchema",
]
