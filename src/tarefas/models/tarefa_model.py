"""Modelo SQLModel e enums do modulo tarefas."""

from datetime import datetime, timezone
from enum import Enum

from sqlalchemy import CheckConstraint, Column, DateTime, String
from sqlalchemy import Enum as SAEnum

from src.database.base import Base
from sqlmodel import Field


class TipoTarefa(str, Enum):
    """Classificacao da tarefa."""

    PESSOAL = "pessoal"
    EQUIPE = "equipe"


class PrioridadeTarefa(str, Enum):
    """Niveis de prioridade permitidos."""

    BAIXA = "baixa"
    MEDIA = "media"
    ALTA = "alta"
    CRITICA = "critica"


class VisibilidadeTarefa(str, Enum):
    """Visibilidade da tarefa."""

    PUBLICA = "publica"
    PRIVADA = "privada"


class EscopoPrivacidadeTarefa(str, Enum):
    """Regras de acesso para tarefas privadas."""

    CRIADOR = "criador"
    GRUPO = "grupo"


class Tarefa(Base, table=True):
    """Tabela de tarefas da aplicacao."""

    __tablename__ = "tarefas"
    __table_args__ = (
        CheckConstraint(
            "("
            "visibilidade = 'publica' AND "
            "escopo_privacidade IS NULL AND "
            "grupo_nome IS NULL"
            ") OR ("
            "visibilidade = 'privada' AND "
            "escopo_privacidade IS NOT NULL"
            ")",
            name="ck_tarefas_regras_visibilidade",
        ),
        CheckConstraint(
            "escopo_privacidade IS NULL OR "
            "escopo_privacidade = 'criador' OR "
            "(escopo_privacidade = 'grupo' AND grupo_nome IS NOT NULL)",
            name="ck_tarefas_grupo_privado",
        ),
    )

    id: int | None = Field(default=None, primary_key=True, index=True)
    titulo: str = Field(
        sa_column=Column(String(140), nullable=False),
    )
    descricao: str | None = Field(
        default=None,
        sa_column=Column(String(500), nullable=True),
    )
    concluida: bool = Field(default=False)
    tipo: TipoTarefa = Field(
        default=TipoTarefa.PESSOAL,
        sa_column=Column(
            SAEnum(
                TipoTarefa,
                native_enum=False,
                length=20,
                values_callable=lambda enum_cls: [
                    item.value for item in enum_cls
                ],
            ),
            nullable=False,
            default=TipoTarefa.PESSOAL.value,
            server_default=TipoTarefa.PESSOAL.value,
        ),
    )
    prioridade: PrioridadeTarefa = Field(
        default=PrioridadeTarefa.MEDIA,
        sa_column=Column(
            SAEnum(
                PrioridadeTarefa,
                native_enum=False,
                length=20,
                values_callable=lambda enum_cls: [
                    item.value for item in enum_cls
                ],
            ),
            nullable=False,
            default=PrioridadeTarefa.MEDIA.value,
            server_default=PrioridadeTarefa.MEDIA.value,
        ),
    )
    visibilidade: VisibilidadeTarefa = Field(
        default=VisibilidadeTarefa.PUBLICA,
        sa_column=Column(
            SAEnum(
                VisibilidadeTarefa,
                native_enum=False,
                length=20,
                values_callable=lambda enum_cls: [
                    item.value for item in enum_cls
                ],
            ),
            nullable=False,
            default=VisibilidadeTarefa.PUBLICA.value,
            server_default=VisibilidadeTarefa.PUBLICA.value,
        ),
    )
    escopo_privacidade: EscopoPrivacidadeTarefa | None = Field(
        default=None,
        sa_column=Column(
            SAEnum(
                EscopoPrivacidadeTarefa,
                native_enum=False,
                length=20,
                values_callable=lambda enum_cls: [
                    item.value for item in enum_cls
                ],
            ),
            nullable=True,
        ),
    )
    criador_id: str = Field(
        sa_column=Column(String(64), nullable=False),
    )
    grupo_nome: str | None = Field(
        default=None,
        sa_column=Column(String(64), nullable=True),
    )
    criado_em: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )
    atualizado_em: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )
