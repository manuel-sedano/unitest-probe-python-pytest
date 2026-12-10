import pytest

from src.task_service import TaskService


def test_task_2_1_01_add_returns_complete_default_task_and_retains_it():
    """task-2-1-01: A normal title creates a retained incomplete task."""
    service = TaskService()

    created = service.add("Buy groceries")

    assert created.title == "Buy groceries"
    assert isinstance(created.id, str)
    assert created.id
    assert created.completed is False
    assert service.list() == [created]


def test_task_2_1_02_each_add_generates_a_distinct_retained_id():
    """task-2-1-02: Each create call receives its own non-empty identifier."""
    service = TaskService()

    first = service.add("First task")
    second = service.add("Second task")

    assert first.title == "First task"
    assert second.title == "Second task"
    assert isinstance(first.id, str)
    assert isinstance(second.id, str)
    assert first.id
    assert second.id
    assert first.id != second.id
    assert service.list() == [first, second]


def test_task_2_1_03_blank_title_is_rejected_without_storing_a_task():
    """task-2-1-03: Empty titles fail validation before storage."""
    service = TaskService()

    with pytest.raises(ValueError):
        service.add("")

    assert service.list() == []
