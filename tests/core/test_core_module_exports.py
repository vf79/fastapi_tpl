"""Testes de exportacao do modulo core."""

from src import core


def test_core_exports_expected_symbols():
    """Valida que o pacote core exporta API publica esperada."""
    assert "build_settings" in core.__all__
    assert "get_settings" in core.__all__
    assert "get_database_url" in core.__all__
    assert "get_auth_config" in core.__all__
