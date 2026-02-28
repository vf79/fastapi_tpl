"""Rotas HTTP do modulo padrao da aplicacao."""

from fastapi import APIRouter, HTTPException, status

router = APIRouter()


@router.get("/")
async def read_root():
    """Retorna a mensagem principal da aplicacao."""
    return {"message": "Executando via APIRouter!"}


@router.get("/erro_interno")
async def read_erro_interno():
    """Simula um erro interno para testes de tratamento de falhas."""
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Erro no servidor, contate o administrador do serviço.",
    )
