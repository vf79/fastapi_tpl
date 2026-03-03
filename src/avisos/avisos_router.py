"""Rotas HTTP do modulo de avisos."""

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from src.avisos.schemas import AvisoCreateSchema, AvisoResponseSchema
from src.avisos.schemas import AvisoUpdateSchema, AvisosResponseSchema
from src.avisos.services import create_aviso, delete_aviso, get_aviso_by_id
from src.avisos.services import list_avisos, patch_aviso, update_aviso
from src.database.session import get_db

router = APIRouter(prefix="/avisos", tags=["avisos"])


@router.get("/", response_model=AvisosResponseSchema)
async def read_avisos(db: Session = Depends(get_db)) -> AvisosResponseSchema:
    """Retorna a lista de avisos cadastrados."""
    return AvisosResponseSchema(avisos=list_avisos(db))


@router.get("/{aviso_id}", response_model=AvisoResponseSchema)
async def read_aviso(
    aviso_id: int, db: Session = Depends(get_db)
) -> AvisoResponseSchema:
    """Retorna um aviso pelo identificador."""
    aviso = get_aviso_by_id(db, aviso_id)
    if aviso is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aviso nao encontrado.",
        )
    return aviso


@router.post(
    "/",
    response_model=AvisoResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
async def add_aviso(
    payload: AvisoCreateSchema, db: Session = Depends(get_db)
) -> AvisoResponseSchema:
    """Adiciona um novo aviso."""
    return create_aviso(db, payload)


@router.put("/{aviso_id}", response_model=AvisoResponseSchema)
async def replace_aviso(
    aviso_id: int,
    payload: AvisoCreateSchema,
    db: Session = Depends(get_db),
) -> AvisoResponseSchema:
    """Atualiza completamente um aviso."""
    aviso = get_aviso_by_id(db, aviso_id)
    if aviso is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aviso nao encontrado.",
        )
    return update_aviso(db, aviso, payload)


@router.patch("/{aviso_id}", response_model=AvisoResponseSchema)
async def edit_aviso(
    aviso_id: int,
    payload: AvisoUpdateSchema,
    db: Session = Depends(get_db),
) -> AvisoResponseSchema:
    """Edita parcialmente um aviso."""
    aviso = get_aviso_by_id(db, aviso_id)
    if aviso is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aviso nao encontrado.",
        )
    return patch_aviso(db, aviso, payload)


@router.delete("/{aviso_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_aviso(
    aviso_id: int, db: Session = Depends(get_db)
) -> Response:
    """Remove um aviso existente."""
    aviso = get_aviso_by_id(db, aviso_id)
    if aviso is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aviso nao encontrado.",
        )
    delete_aviso(db, aviso)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
