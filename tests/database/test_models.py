"""Testes dos modelos SQLAlchemy."""

from src.database.models import Aviso


def test_aviso_model_metadata():
    """Valida mapeamento basico da tabela de avisos."""
    assert Aviso.__tablename__ == "avisos"
    assert "id" in Aviso.__table__.c
    assert "titulo" in Aviso.__table__.c
