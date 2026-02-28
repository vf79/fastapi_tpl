"""Modelos de banco usados pelo Alembic e pela aplicacao."""

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.database.base import Base


class Aviso(Base):
    """Tabela de avisos exibidos pela API."""

    __tablename__ = "avisos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    titulo: Mapped[str] = mapped_column(String(120), nullable=False)
