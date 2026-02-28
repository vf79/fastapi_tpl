"""Rotas HTTP do modulo de avisos."""

from fastapi import APIRouter

router = APIRouter(prefix="/avisos", tags=["avisos"])


@router.get("/")
async def read_avisos():
    """Retorna a lista de avisos padrao da API."""
    return {"avisos": ["API no ar", "Modulo de avisos ativo"]}
