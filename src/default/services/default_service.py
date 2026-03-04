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


def get_aviso_not_found_error_detail() -> DefaultErrorSchema:
    """Monta payload de aviso nao encontrado."""
    return DefaultErrorSchema(detail="Aviso nao encontrado.")


def get_tarefa_not_found_error_detail() -> DefaultErrorSchema:
    """Monta payload de tarefa nao encontrada."""
    return DefaultErrorSchema(detail="Tarefa nao encontrada.")


def get_tarefa_visibility_error_detail() -> DefaultErrorSchema:
    """Monta payload de regra invalida de visibilidade de tarefa."""
    return DefaultErrorSchema(
        detail="Tarefa publica nao aceita escopo_privacidade nem grupo_nome."
    )


def get_validation_error_detail() -> list[dict[str, object]]:
    """Monta payload no formato padrao de erro de validacao 422."""
    return [
        {
            "type": "missing",
            "loc": ["body", "titulo"],
            "msg": "Field required",
            "input": {},
        }
    ]
