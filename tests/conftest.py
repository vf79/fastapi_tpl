"""Configuracoes e fixtures compartilhadas para os testes."""

import pytest
from httpx import ASGITransport, AsyncClient

from src.default.main import app

MARKER = """\
unit: Mark unit tests
integration: Mark integration tests
high: High Priority
medium: Medium Priority
low: Low Priority
esp: Priority now
"""


def pytest_configure(config):
    """Get markers config."""
    for line in MARKER.split("\n"):
        config.addinivalue_line("markers", line)


@pytest.fixture(name="async_client")
async def async_client():
    """Cria cliente HTTP assincrono acoplado ao app ASGI."""
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
        headers={"Content-Type": "application/json"},
    ) as client:
        yield client
