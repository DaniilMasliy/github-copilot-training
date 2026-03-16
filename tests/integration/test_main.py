import pytest
from httpx import AsyncClient

from app.models import TaskStatus


@pytest.mark.asyncio
@pytest.mark.integration
async def test_status_returns_ok(client: AsyncClient) -> None:
    response = await client.get("/status")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
@pytest.mark.integration
async def test_tasks_returns_all_seeded_tasks(client: AsyncClient) -> None:
    response = await client.get("/tasks")
    payload = response.json()

    assert response.status_code == 200
    assert isinstance(payload, list)
    assert len(payload) == 3


@pytest.mark.asyncio
@pytest.mark.integration
async def test_report_returns_expected_metrics(client: AsyncClient) -> None:
    response = await client.get("/report")

    assert response.status_code == 200
    assert response.json() == {
        "total_tasks": 3,
        "completed_tasks": 1,
        "total_hours_spent": 23.5,
        "completion_rate": 0.33,
    }


@pytest.mark.asyncio
@pytest.mark.integration
async def test_log_task_returns_created_task(client: AsyncClient) -> None:
    response = await client.post(
        "/log_task",
        json={"task_id": 0, "title": "Fix diagnostics", "status": TaskStatus.PENDING, "hours_spent": 2.0},
    )
    payload = response.json()

    assert response.status_code == 200
    assert payload["task_id"] == 4
    assert payload["title"] == "Fix diagnostics"
    assert payload["status"] == "pending"
    assert payload["hours_spent"] == 2.0


@pytest.mark.asyncio
@pytest.mark.integration
async def test_log_task_rejects_invalid_payload(client: AsyncClient) -> None:
    response = await client.post("/log_task", json={"title": "bad payload"})

    assert response.status_code == 422
