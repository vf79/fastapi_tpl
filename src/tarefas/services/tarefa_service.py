"""Regras de negocio do modulo tarefas."""

from datetime import datetime, timezone

from sqlalchemy import case, select
from sqlalchemy.orm import Session

from src.tarefas.models import EscopoPrivacidadeTarefa
from src.tarefas.models import PrioridadeTarefa
from src.tarefas.models import Tarefa, VisibilidadeTarefa
from src.tarefas.schemas import TarefaCreateSchema, TarefaUpdateSchema


def _prioridade_order_case():
    return case(
        (Tarefa.prioridade == PrioridadeTarefa.CRITICA, 0),
        (Tarefa.prioridade == PrioridadeTarefa.ALTA, 1),
        (Tarefa.prioridade == PrioridadeTarefa.MEDIA, 2),
        else_=3,
    )


def _can_read_tarefa(
    tarefa: Tarefa, solicitante_id: str | None, grupo_nome: str | None
) -> bool:
    if tarefa.visibilidade == VisibilidadeTarefa.PUBLICA:
        return True

    if tarefa.escopo_privacidade == EscopoPrivacidadeTarefa.CRIADOR:
        return solicitante_id is not None and tarefa.criador_id == solicitante_id

    if tarefa.escopo_privacidade == EscopoPrivacidadeTarefa.GRUPO:
        return grupo_nome is not None and tarefa.grupo_nome == grupo_nome

    return False


def _validate_visibilidade_fields(
    visibilidade: VisibilidadeTarefa,
    escopo_privacidade: EscopoPrivacidadeTarefa | None,
    grupo_nome: str | None,
) -> None:
    if visibilidade == VisibilidadeTarefa.PUBLICA:
        if escopo_privacidade is not None or grupo_nome is not None:
            raise ValueError(
                "Tarefa publica nao aceita escopo_privacidade nem grupo_nome."
            )
        return

    if escopo_privacidade is None:
        raise ValueError("Tarefa privada exige escopo_privacidade.")

    if escopo_privacidade == EscopoPrivacidadeTarefa.CRIADOR:
        if grupo_nome is not None:
            raise ValueError(
                "Tarefa privada de criador nao aceita grupo_nome."
            )
        return

    if grupo_nome is None:
        raise ValueError("Tarefa privada de grupo exige grupo_nome.")


def list_tarefas(
    db: Session, solicitante_id: str | None, grupo_nome: str | None
) -> list[Tarefa]:
    """Lista tarefas visiveis para o solicitante."""
    tarefas = list(
        db.scalars(
            select(Tarefa).order_by(_prioridade_order_case(), Tarefa.id)
        )
    )
    return [
        tarefa
        for tarefa in tarefas
        if _can_read_tarefa(tarefa, solicitante_id, grupo_nome)
    ]


def get_tarefa_by_id(db: Session, tarefa_id: int) -> Tarefa | None:
    """Busca tarefa por id."""
    return db.get(Tarefa, tarefa_id)


def can_read_tarefa(
    tarefa: Tarefa, solicitante_id: str | None, grupo_nome: str | None
) -> bool:
    """Valida se solicitante pode ler a tarefa."""
    return _can_read_tarefa(tarefa, solicitante_id, grupo_nome)


def create_tarefa(db: Session, payload: TarefaCreateSchema) -> Tarefa:
    """Cria tarefa e persiste no banco."""
    _validate_visibilidade_fields(
        payload.visibilidade,
        payload.escopo_privacidade,
        payload.grupo_nome,
    )
    tarefa = Tarefa(**payload.model_dump())
    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)
    return tarefa


def update_tarefa(
    db: Session, tarefa: Tarefa, payload: TarefaCreateSchema
) -> Tarefa:
    """Substitui os dados da tarefa existente (PUT)."""
    _validate_visibilidade_fields(
        payload.visibilidade,
        payload.escopo_privacidade,
        payload.grupo_nome,
    )
    for key, value in payload.model_dump().items():
        setattr(tarefa, key, value)
    tarefa.atualizado_em = datetime.now(timezone.utc)

    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)
    return tarefa


def patch_tarefa(
    db: Session, tarefa: Tarefa, payload: TarefaUpdateSchema
) -> Tarefa:
    """Atualiza parcialmente os dados da tarefa (PATCH)."""
    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(tarefa, key, value)

    _validate_visibilidade_fields(
        tarefa.visibilidade,
        tarefa.escopo_privacidade,
        tarefa.grupo_nome,
    )
    tarefa.atualizado_em = datetime.now(timezone.utc)

    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)
    return tarefa


def conclude_tarefa(db: Session, tarefa: Tarefa, concluida: bool = True) -> Tarefa:
    """Marca tarefa como concluida."""
    tarefa.concluida = concluida
    tarefa.atualizado_em = datetime.now(timezone.utc)
    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)
    return tarefa


def delete_tarefa(db: Session, tarefa: Tarefa) -> None:
    """Remove tarefa do banco."""
    db.delete(tarefa)
    db.commit()
