from copy import deepcopy
from typing import Any, AsyncIterator, Dict, Iterator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from app.main import MOCK_TASKS, app as fastapi_app
from app.models import DeveloperTask


@pytest.fixture
def app() -> Any:
    """Expose FastAPI app for tests."""
    return fastapi_app


@pytest_asyncio.fixture
async def client(app: Any) -> AsyncIterator[AsyncClient]:
    """Shared AsyncClient fixture for integration tests."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as async_client:
        yield async_client


@pytest.fixture
def db_session() -> Dict[str, str]:
    """Placeholder db fixture to satisfy project testing contract."""
    return {"engine": "in-memory"}


@pytest.fixture
def auth_token() -> str:
    """Placeholder auth token fixture to satisfy project testing contract."""
    return "test-token"


@pytest.fixture(autouse=True)
def reset_mock_tasks() -> Iterator[None]:
    """Keep test cases isolated when endpoints mutate the in-memory store."""
    original_tasks = deepcopy(MOCK_TASKS)
    try:
        yield
    finally:
        MOCK_TASKS.clear()
        for task_id, task in original_tasks.items():
            MOCK_TASKS[task_id] = DeveloperTask(**task.model_dump())
