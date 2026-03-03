"""Regras de negocio do modulo default."""

from src.default.models import DefaultMessage
from src.default.schemas import DefaultErrorSchema, DefaultMessageSchema


def get_root_response() -> DefaultMessageSchema:
    """Monta resposta da rota raiz."""
    message = DefaultMessage(content="Executando via APIRouter!")
    return DefaultMessageSchema(message=message.content)


def get_internal_error_detail() -> DefaultErrorSchema:
    """Monta payload padrao para erro interno."""
    return DefaultErrorSchema(
        detail="Erro no servidor, contate o administrador do serviço."
    )
