"""Tests main."""

import subprocess
import sys
from unittest.mock import patch

import pytest


# @pytest.mark.esp
@pytest.mark.unit
def test_main_calls_uvicorn_run_correctly(mock):
    """Verifica se a funcao main inicia com os parametros corretos."""
    # Importação tardia para evitar efeitos colaterais
    from permissoes.main import main

    main()

    mock.assert_called_once()
    args, kwargs = mock.call_args

    # Verifica instância do app
    from permissoes.app import app

    assert args[0] is app

    # Verifica parâmetros
    assert kwargs["host"] == "0.0.0.0"
    assert kwargs["port"] == 8000

    mock.reset_mock()
    mock.assert_not_called()


# @pytest.mark.esp
@pytest.mark.unit
def test_caminho_mock():
    with patch("permissoes.main.main", autospec=True) as mock_main:
        from permissoes.main import main

        main()

        # Se o caminho estiver errado, isso falhará
        mock_main.assert_called_once()
        mock_main.reset_mock()
        mock_main.assert_not_called()


# @pytest.mark.esp
@pytest.mark.unit
def test_debug_caminho():
    with patch("permissoes.main.main") as mock_main:
        # print(f"Mock object: {mock_main}")
        # print(f"Mock target: {mock_main._mock_target}")  # Exibe o caminho alvo

        from permissoes.main import main

        main()

        mock_main.assert_called_once()
        mock_main.reset_mock()
        mock_main.assert_not_called()
