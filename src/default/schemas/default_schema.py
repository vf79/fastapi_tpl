"""Schemas pydantic do modulo default."""

from pydantic import BaseModel


class DefaultMessageSchema(BaseModel):
    """Payload da rota principal."""

    message: str


class DefaultErrorSchema(BaseModel):
    """Payload de erro padrao."""

    detail: str
