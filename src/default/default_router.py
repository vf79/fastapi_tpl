"""Rotas HTTP do modulo padrao da aplicacao."""

from fastapi import APIRouter, HTTPException, status

from src.default.schemas import DefaultMessageSchema
from src.default.services import (
    get_aviso_not_found_error_detail,
    get_internal_error_detail,
    get_root_response,
    get_tarefa_not_found_error_detail,
    get_tarefa_visibility_error_detail,
    get_validation_error_detail,
)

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


@router.get("/erros/avisos/nao_encontrado")
async def read_aviso_not_found_error():
    """Simula erro 404 do modulo de avisos."""
    error_payload = get_aviso_not_found_error_detail()
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=error_payload.detail,
    )


@router.get("/erros/tarefas/nao_encontrada")
async def read_tarefa_not_found_error():
    """Simula erro 404 do modulo de tarefas."""
    error_payload = get_tarefa_not_found_error_detail()
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=error_payload.detail,
    )


@router.get("/erros/tarefas/visibilidade_invalida")
async def read_tarefa_visibility_error():
    """Simula erro 422 de regra de negocio do modulo de tarefas."""
    error_payload = get_tarefa_visibility_error_detail()
    raise HTTPException(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        detail=error_payload.detail,
    )


@router.get("/erros/validacao/payload_invalido")
async def read_payload_validation_error():
    """Simula erro 422 de validacao de payload dos modulos."""
    raise HTTPException(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        detail=get_validation_error_detail(),
    )
