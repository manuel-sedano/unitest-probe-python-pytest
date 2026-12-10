import pytest

from src.task_service import TaskItem, TaskService


def test_subtask_2_1_001_add_returns_created_task_with_default_completion() -> None:
    """GENERATED_TEST_CASE: subtask-2-1-001 | Add a valid titled task."""
    service = TaskService()

    item = service.add("demo")

    assert isinstance(item, TaskItem)
    assert item.title == "demo"
    assert isinstance(item.id, str)
    assert item.id
    assert item.completed is False


def test_subtask_2_1_002_add_persists_tasks_in_insertion_order() -> None:
    """GENERATED_TEST_CASE: subtask-2-1-002 | Persist each created task in the in-memory service."""
    service = TaskService()

    first = service.add("first")
    assert service.list() == [first]
    assert service.list()[0] is first

    second = service.add("second")

    assert service.list() == [first, second]
    assert service.list()[0] is first
    assert service.list()[1] is second


def test_subtask_2_1_003_add_generates_distinct_non_empty_ids() -> None:
    """GENERATED_TEST_CASE: subtask-2-1-003 | Generate distinct IDs for separate creates."""
    service = TaskService()

    first = service.add("first")
    second = service.add("second")

    assert first.id
    assert second.id
    assert first.id != second.id


def test_subtask_2_1_004_add_rejects_blank_titles_without_persisting() -> None:
    """GENERATED_TEST_CASE: subtask-2-1-004 | Reject invalid create titles."""
    service = TaskService()

    for title in ("", "   \t\n"):
        with pytest.raises(ValueError):
            service.add(title)

    assert service.list() == []
