import pytest

from app.main import fetch_all_tasks, generate_productivity_report


@pytest.mark.asyncio
async def test_fetch_all_tasks_returns_seeded_items() -> None:
    tasks = await fetch_all_tasks()

    assert len(tasks) == 3


@pytest.mark.asyncio
async def test_generate_productivity_report_calculates_expected_values() -> None:
    report = await generate_productivity_report()

    assert report.total_tasks == 3
    assert report.completed_tasks == 1
    assert report.total_hours_spent == 23.5
    assert report.completion_rate == 0.33
