"""Test settings."""

import pytest


# @pytest.mark.esp
@pytest.mark.unit
def test_config(permissoes_settings):
    """Test config environment."""
    permissoes_settings.setenv("production")
    assert permissoes_settings.ambiente == "producao"
    permissoes_settings.setenv("development")
    assert permissoes_settings.ambiente == "desenvolvimento"
    permissoes_settings.setenv("testing")
    assert permissoes_settings.ambiente == "testes"


# @pytest.mark.esp
@pytest.mark.unit
def test_positive_secrets(permissoes_settings):
    """Test config secrets"""
    assert (
        permissoes_settings.token
        == "AWQY8gxfCYS2lTu0YBINBXQehwjvLj1zKq_yrvPw8kg"
    )


# @pytest.mark.esp
@pytest.mark.unit
def test_negative_secrets(permissoes_settings):
    assert (
        permissoes_settings.token
        != "AWQY8gxfCYS2lTu0YBINBXQehwjvLj1zKq_yrvPw8k6"
    )
