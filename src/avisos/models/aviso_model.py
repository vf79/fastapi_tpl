"""Modelo SQLModel e enums do modulo avisos."""

from datetime import datetime
from enum import Enum

from sqlalchemy import JSON, CheckConstraint, Column, DateTime, SmallInteger
from sqlalchemy import Enum as SAEnum
from sqlalchemy import String

from src.database.base import Base
from sqlmodel import Field


class NivelAcesso(str, Enum):
    """Niveis de acesso disponiveis para o aviso."""

    PUBLICO = "publico"
    PRIVADO = "privado"


class CategoriaAcessoPrivado(str, Enum):
    """Categorias usadas quando o aviso e privado."""

    ADMINISTRATIVO = "administrativo"
    USUARIO = "usuario"
    ESPECIFICO = "especifico"


class EscopoGrupos(str, Enum):
    """Escopo de grupos para avisos privados."""

    TODOS = "todos"
    GRUPOS = "grupos"


class Aviso(Base, table=True):
    """Tabela de avisos exibidos pela API."""

    __tablename__ = "avisos"
    __table_args__ = (
        CheckConstraint(
            "prioridade BETWEEN 0 AND 4",
            name="ck_avisos_prioridade",
        ),
        CheckConstraint(
            "data_fim >= data_inicio",
            name="ck_avisos_periodo_valido",
        ),
        CheckConstraint(
            "("
            "nivel_acesso = 'publico' AND "
            "categoria_privada IS NULL AND "
            "escopo_grupos IS NULL AND "
            "grupos IS NULL"
            ") OR ("
            "nivel_acesso = 'privado' AND "
            "categoria_privada IS NOT NULL AND "
            "escopo_grupos IS NOT NULL"
            ")",
            name="ck_avisos_regras_acesso",
        ),
        CheckConstraint(
            "escopo_grupos IS NULL OR "
            "escopo_grupos = 'todos' OR "
            "(escopo_grupos = 'grupos' AND grupos IS NOT NULL)",
            name="ck_avisos_grupos_privados",
        ),
    )

    id: int | None = Field(default=None, primary_key=True, index=True)
    titulo: str = Field(
        sa_column=Column(String(120), nullable=False),
    )
    data_inicio: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )
    data_fim: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )
    prioridade: int = Field(
        default=0,
        sa_column=Column(
            SmallInteger,
            nullable=False,
            default=0,
            server_default="0",
        ),
    )
    nivel_acesso: NivelAcesso = Field(
        default=NivelAcesso.PUBLICO,
        sa_column=Column(
            SAEnum(
                NivelAcesso,
                native_enum=False,
                length=20,
                values_callable=lambda enum_cls: [
                    item.value for item in enum_cls
                ],
            ),
            nullable=False,
            default=NivelAcesso.PUBLICO.value,
            server_default=NivelAcesso.PUBLICO.value,
        ),
    )
    categoria_privada: CategoriaAcessoPrivado | None = Field(
        default=None,
        sa_column=Column(
            SAEnum(
                CategoriaAcessoPrivado,
                native_enum=False,
                length=20,
                values_callable=lambda enum_cls: [
                    item.value for item in enum_cls
                ],
            ),
            nullable=True,
        ),
    )
    escopo_grupos: EscopoGrupos | None = Field(
        default=None,
        sa_column=Column(
            SAEnum(
                EscopoGrupos,
                native_enum=False,
                length=20,
                values_callable=lambda enum_cls: [
                    item.value for item in enum_cls
                ],
            ),
            nullable=True,
        ),
    )
    grupos: list[str] | None = Field(
        default=None,
        sa_column=Column(
            JSON(none_as_null=True),
            nullable=True,
        ),
    )
