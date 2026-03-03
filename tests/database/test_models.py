"""Testes dos modelos SQLAlchemy."""

from src.database.models import (
    Aviso,
    CategoriaAcessoPrivado,
    EscopoGrupos,
    NivelAcesso,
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
