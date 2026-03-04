"""Schemas pydantic do modulo tarefas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator

from src.tarefas.models import EscopoPrivacidadeTarefa
from src.tarefas.models import PrioridadeTarefa
from src.tarefas.models import TipoTarefa, VisibilidadeTarefa


class TarefaBaseSchema(BaseModel):
    """Campos compartilhados de tarefa."""

    titulo: str = Field(min_length=1, max_length=140)
    descricao: str | None = Field(default=None, max_length=500)
    tipo: TipoTarefa = TipoTarefa.PESSOAL
    prioridade: PrioridadeTarefa = PrioridadeTarefa.MEDIA
    visibilidade: VisibilidadeTarefa = VisibilidadeTarefa.PUBLICA
    escopo_privacidade: EscopoPrivacidadeTarefa | None = None
    criador_id: str = Field(min_length=1, max_length=64)
    grupo_nome: str | None = Field(default=None, min_length=1, max_length=64)

    @model_validator(mode="after")
    def validate_visibilidade_privada(self):
        """Aplica regras de consistencia para acesso publico/privado."""
        if self.visibilidade == VisibilidadeTarefa.PUBLICA:
            if self.escopo_privacidade is not None or self.grupo_nome is not None:
                raise ValueError(
                    "Tarefa publica nao pode ter escopo_privacidade nem grupo_nome."
                )
            return self

        if self.escopo_privacidade is None:
            raise ValueError(
                "Tarefa privada exige escopo_privacidade definido."
            )

        if self.escopo_privacidade == EscopoPrivacidadeTarefa.CRIADOR:
            if self.grupo_nome is not None:
                raise ValueError(
                    "Tarefa privada por criador nao pode ter grupo_nome."
                )
            return self

        if self.grupo_nome is None:
            raise ValueError("Tarefa privada por grupo exige grupo_nome.")

        return self


class TarefaCreateSchema(TarefaBaseSchema):
    """Payload para criacao de tarefa."""


class TarefaUpdateSchema(BaseModel):
    """Payload para atualizacao parcial (PATCH)."""

    titulo: str | None = Field(default=None, min_length=1, max_length=140)
    descricao: str | None = Field(default=None, max_length=500)
    concluida: bool | None = None
    tipo: TipoTarefa | None = None
    prioridade: PrioridadeTarefa | None = None
    visibilidade: VisibilidadeTarefa | None = None
    escopo_privacidade: EscopoPrivacidadeTarefa | None = None
    criador_id: str | None = Field(default=None, min_length=1, max_length=64)
    grupo_nome: str | None = Field(default=None, min_length=1, max_length=64)


class TarefaConcluirSchema(BaseModel):
    """Payload para marcar tarefa como concluida."""

    concluida: bool = True


class TarefaResponseSchema(TarefaBaseSchema):
    """Payload de saida de tarefa."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    concluida: bool
    criado_em: datetime
    atualizado_em: datetime


class TarefasResponseSchema(BaseModel):
    """Payload da rota de listagem de tarefas."""

    tarefas: list[TarefaResponseSchema]
