"""Schemas pydantic do modulo avisos."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from src.avisos.models import CategoriaAcessoPrivado
from src.avisos.models import EscopoGrupos, NivelAcesso


class AvisoBaseSchema(BaseModel):
    """Campos compartilhados do aviso."""

    titulo: str = Field(min_length=1, max_length=120)
    data_inicio: datetime
    data_fim: datetime
    prioridade: int = Field(ge=0, le=4, default=0)
    nivel_acesso: NivelAcesso = NivelAcesso.PUBLICO
    categoria_privada: CategoriaAcessoPrivado | None = None
    escopo_grupos: EscopoGrupos | None = None
    grupos: list[str] | None = None


class AvisoCreateSchema(AvisoBaseSchema):
    """Payload para criacao de aviso."""


class AvisoUpdateSchema(BaseModel):
    """Payload para atualizacao parcial (PATCH)."""

    titulo: str | None = Field(default=None, min_length=1, max_length=120)
    data_inicio: datetime | None = None
    data_fim: datetime | None = None
    prioridade: int | None = Field(default=None, ge=0, le=4)
    nivel_acesso: NivelAcesso | None = None
    categoria_privada: CategoriaAcessoPrivado | None = None
    escopo_grupos: EscopoGrupos | None = None
    grupos: list[str] | None = None


class AvisoResponseSchema(AvisoBaseSchema):
    """Payload de saida do aviso."""

    model_config = ConfigDict(from_attributes=True)

    id: int


class AvisosResponseSchema(BaseModel):
    """Payload da rota de listagem de avisos."""

    avisos: list[AvisoResponseSchema]
