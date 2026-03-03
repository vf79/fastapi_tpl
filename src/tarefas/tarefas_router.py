"""Rotas HTTP do modulo de tarefas."""

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from src.database.session import get_db
from src.tarefas.schemas import TarefaConcluirSchema
from src.tarefas.schemas import TarefaCreateSchema, TarefaResponseSchema
from src.tarefas.schemas import TarefaUpdateSchema, TarefasResponseSchema
from src.tarefas.services import can_read_tarefa, conclude_tarefa
from src.tarefas.services import create_tarefa, delete_tarefa, get_tarefa_by_id
from src.tarefas.services import list_tarefas, patch_tarefa, update_tarefa

router = APIRouter(prefix="/tarefas", tags=["tarefas"])


@router.get("/", response_model=TarefasResponseSchema)
async def read_tarefas(
    solicitante_id: str | None = None,
    grupo_nome: str | None = None,
    db: Session = Depends(get_db),
) -> TarefasResponseSchema:
    """Retorna tarefas visiveis para o solicitante."""
    return TarefasResponseSchema(
        tarefas=list_tarefas(db, solicitante_id, grupo_nome)
    )


@router.get("/{tarefa_id}", response_model=TarefaResponseSchema)
async def read_tarefa(
    tarefa_id: int,
    solicitante_id: str | None = None,
    grupo_nome: str | None = None,
    db: Session = Depends(get_db),
) -> TarefaResponseSchema:
    """Retorna uma tarefa por id, respeitando a visibilidade."""
    tarefa = get_tarefa_by_id(db, tarefa_id)
    if tarefa is None or not can_read_tarefa(tarefa, solicitante_id, grupo_nome):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa nao encontrada.",
        )
    return tarefa


@router.post(
    "/",
    response_model=TarefaResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
async def add_tarefa(
    payload: TarefaCreateSchema, db: Session = Depends(get_db)
) -> TarefaResponseSchema:
    """Adiciona uma nova tarefa."""
    try:
        return create_tarefa(db, payload)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        ) from error


@router.put("/{tarefa_id}", response_model=TarefaResponseSchema)
async def replace_tarefa(
    tarefa_id: int,
    payload: TarefaCreateSchema,
    db: Session = Depends(get_db),
) -> TarefaResponseSchema:
    """Atualiza completamente uma tarefa."""
    tarefa = get_tarefa_by_id(db, tarefa_id)
    if tarefa is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa nao encontrada.",
        )
    try:
        return update_tarefa(db, tarefa, payload)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        ) from error


@router.patch("/{tarefa_id}", response_model=TarefaResponseSchema)
async def edit_tarefa(
    tarefa_id: int,
    payload: TarefaUpdateSchema,
    db: Session = Depends(get_db),
) -> TarefaResponseSchema:
    """Edita parcialmente uma tarefa."""
    tarefa = get_tarefa_by_id(db, tarefa_id)
    if tarefa is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa nao encontrada.",
        )
    try:
        return patch_tarefa(db, tarefa, payload)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        ) from error


@router.patch("/{tarefa_id}/concluir", response_model=TarefaResponseSchema)
async def finish_tarefa(
    tarefa_id: int,
    payload: TarefaConcluirSchema,
    db: Session = Depends(get_db),
) -> TarefaResponseSchema:
    """Marca uma tarefa como concluida."""
    tarefa = get_tarefa_by_id(db, tarefa_id)
    if tarefa is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa nao encontrada.",
        )
    return conclude_tarefa(db, tarefa, payload.concluida)


@router.delete("/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_tarefa(
    tarefa_id: int, db: Session = Depends(get_db)
) -> Response:
    """Remove uma tarefa existente."""
    tarefa = get_tarefa_by_id(db, tarefa_id)
    if tarefa is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa nao encontrada.",
        )
    delete_tarefa(db, tarefa)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
