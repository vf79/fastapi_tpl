"""Rotas HTTP do modulo padrao da aplicacao."""

from fastapi import APIRouter, HTTPException, status

from src.default.schemas import DefaultMessageSchema
from src.default.services import get_internal_error_detail, get_root_response

router = APIRouter()


@router.get("/", response_model=DefaultMessageSchema)
async def read_root() -> DefaultMessageSchema:
    """Retorna a mensagem principal da aplicacao."""
    return get_root_response()


@router.get("/erro_interno")
async def read_erro_interno():
    """Simula um erro interno para testes de tratamento de falhas."""
    error_payload = get_internal_error_detail()
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail=error_payload.detail,
    )
