from unittest.mock import patch

import pytest
from httpx import ASGITransport, AsyncClient

from permissoes.app import app
from permissoes.config import get_settings

# Adiciona o diretório src ao PYTHONPATH
# root_dir = Path(__file__).parent.parent
# sys.path.insert(0, str(root_dir / "src"))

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


@pytest.fixture(name="permissoes_settings")
def settings_fixture():
    """Get settings from config."""
    settings = get_settings()
    return settings


@pytest.fixture(name="mock")
def mock_uvicorn_run():
    with patch("uvicorn.run") as mock:
        yield mock


@pytest.fixture(name="async_client")
async def async_client():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test/",
        headers={"Content-Type": "application/json"},
    ) as client:
        yield client
