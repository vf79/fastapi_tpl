"""Testes dos modelos SQLAlchemy."""

from src.database.models import (
    Aviso,
    CategoriaAcessoPrivado,
    EscopoPrivacidadeTarefa,
    EscopoGrupos,
    NivelAcesso,
    PrioridadeTarefa,
    Tarefa,
    TipoTarefa,
    VisibilidadeTarefa,
)


def test_aviso_model_metadata():
    """Valida mapeamento basico da tabela de avisos."""
    assert Aviso.__tablename__ == "avisos"

    assert "id" in Aviso.__table__.c
    assert "titulo" in Aviso.__table__.c
    assert "data_inicio" in Aviso.__table__.c
    assert "data_fim" in Aviso.__table__.c
    assert "prioridade" in Aviso.__table__.c
    assert "nivel_acesso" in Aviso.__table__.c
    assert "categoria_privada" in Aviso.__table__.c
    assert "escopo_grupos" in Aviso.__table__.c
    assert "grupos" in Aviso.__table__.c


def test_aviso_model_constraints():
    """Valida constraints de prioridade, periodo e regras de acesso."""
    constraints = {item.name for item in Aviso.__table__.constraints}

    assert "ck_avisos_prioridade" in constraints
    assert "ck_avisos_periodo_valido" in constraints
    assert "ck_avisos_regras_acesso" in constraints
    assert "ck_avisos_grupos_privados" in constraints


def test_aviso_enums_values():
    """Valida os valores dos enums de acesso e grupos."""
    assert NivelAcesso.PUBLICO.value == "publico"
    assert NivelAcesso.PRIVADO.value == "privado"
    assert CategoriaAcessoPrivado.ADMINISTRATIVO.value == "administrativo"
    assert CategoriaAcessoPrivado.USUARIO.value == "usuario"
    assert CategoriaAcessoPrivado.ESPECIFICO.value == "especifico"
    assert EscopoGrupos.TODOS.value == "todos"
    assert EscopoGrupos.GRUPOS.value == "grupos"


def test_tarefa_model_metadata():
    """Valida mapeamento basico da tabela de tarefas."""
    assert Tarefa.__tablename__ == "tarefas"

    assert "id" in Tarefa.__table__.c
    assert "titulo" in Tarefa.__table__.c
    assert "descricao" in Tarefa.__table__.c
    assert "concluida" in Tarefa.__table__.c
    assert "tipo" in Tarefa.__table__.c
    assert "prioridade" in Tarefa.__table__.c
    assert "visibilidade" in Tarefa.__table__.c
    assert "escopo_privacidade" in Tarefa.__table__.c
    assert "criador_id" in Tarefa.__table__.c
    assert "grupo_nome" in Tarefa.__table__.c
    assert "criado_em" in Tarefa.__table__.c
    assert "atualizado_em" in Tarefa.__table__.c


def test_tarefa_model_constraints():
    """Valida constraints de visibilidade de tarefas."""
    constraints = {item.name for item in Tarefa.__table__.constraints}

    assert "ck_tarefas_regras_visibilidade" in constraints
    assert "ck_tarefas_grupo_privado" in constraints


def test_tarefa_enums_values():
    """Valida os valores dos enums de tarefa."""
    assert TipoTarefa.PESSOAL.value == "pessoal"
    assert TipoTarefa.EQUIPE.value == "equipe"
    assert PrioridadeTarefa.BAIXA.value == "baixa"
    assert PrioridadeTarefa.MEDIA.value == "media"
    assert PrioridadeTarefa.ALTA.value == "alta"
    assert PrioridadeTarefa.CRITICA.value == "critica"
    assert VisibilidadeTarefa.PUBLICA.value == "publica"
    assert VisibilidadeTarefa.PRIVADA.value == "privada"
    assert EscopoPrivacidadeTarefa.CRIADOR.value == "criador"
    assert EscopoPrivacidadeTarefa.GRUPO.value == "grupo"
