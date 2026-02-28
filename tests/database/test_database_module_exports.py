"""Testes de exportacao do modulo database."""

from src import database


def test_database_exports_expected_symbols():
    """Valida API publica do pacote database."""
    assert "Base" in database.__all__
    assert "get_engine" in database.__all__
    assert "get_session_local" in database.__all__
    assert "get_db" in database.__all__
