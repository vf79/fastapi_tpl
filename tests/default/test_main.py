"""Testes do entrypoint da aplicacao."""

from unittest.mock import patch

from src.default.main import start


def test_start_calls_uvicorn_run():
    """Valida que o start chama uvicorn com os parametros esperados."""
    with patch("src.default.main.uvicorn.run") as run_mock:
        start()

    run_mock.assert_called_once_with(
        "src.default.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
