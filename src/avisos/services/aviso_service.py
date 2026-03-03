"""Regras de negocio do modulo avisos."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.avisos.models import Aviso
from src.avisos.schemas import AvisoCreateSchema, AvisoUpdateSchema


def list_avisos(db: Session) -> list[Aviso]:
    """Lista avisos cadastrados."""
    return list(db.scalars(select(Aviso).order_by(Aviso.id)))


def get_aviso_by_id(db: Session, aviso_id: int) -> Aviso | None:
    """Busca aviso por id."""
    return db.get(Aviso, aviso_id)


def create_aviso(db: Session, payload: AvisoCreateSchema) -> Aviso:
    """Cria aviso e persiste no banco."""
    aviso = Aviso(**payload.model_dump())
    db.add(aviso)
    db.commit()
    db.refresh(aviso)
    return aviso


def update_aviso(
    db: Session, aviso: Aviso, payload: AvisoCreateSchema
) -> Aviso:
    """Substitui os dados do aviso existente (PUT)."""
    for key, value in payload.model_dump().items():
        setattr(aviso, key, value)

    db.add(aviso)
    db.commit()
    db.refresh(aviso)
    return aviso


def patch_aviso(
    db: Session, aviso: Aviso, payload: AvisoUpdateSchema
) -> Aviso:
    """Atualiza parcialmente os dados do aviso (PATCH)."""
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(aviso, key, value)

    db.add(aviso)
    db.commit()
    db.refresh(aviso)
    return aviso


def delete_aviso(db: Session, aviso: Aviso) -> None:
    """Remove aviso do banco."""
    db.delete(aviso)
    db.commit()
