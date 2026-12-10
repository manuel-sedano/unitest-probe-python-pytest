"""Coverage for task-10-2 runnable pytest suite requirements."""

import uuid

import pytest

from src.task_service import TaskService


def test_task_10_2_01_task_service_is_importable_for_pytest_discovery() -> None:
    """GENERATED_TEST_CASE: task-10-2-01 | targeted suite imports TaskService."""
    assert TaskService is not None


def test_task_10_2_02_add_and_list_in_memory_task() -> None:
    """GENERATED_TEST_CASE: task-10-2-02 | add/list preserves task defaults."""
    service = TaskService()

    item = service.add("Buy groceries")

    assert item.id
    assert str(uuid.UUID(item.id)) == item.id
    assert item.title == "Buy groceries"
    assert item.completed is False
    assert service.list() == [item]


def test_task_10_2_03_complete_existing_task_and_reject_unknown_id() -> None:
    """GENERATED_TEST_CASE: task-10-2-03 | complete persists and unknown IDs fail."""
    service = TaskService()
    item = service.add("Pay rent")

    completed = service.complete(item.id)

    assert completed is item
    assert completed.completed is True
    assert service.list() == [item]
    with pytest.raises(KeyError):
        service.complete("missing-task-id")


def test_task_10_2_04_validate_titles_and_lifecycle_operations() -> None:
    """GENERATED_TEST_CASE: task-10-2-04 | title and lifecycle validation."""
    service = TaskService()
    item = service.add("Original title")

    with pytest.raises(ValueError):
        service.add("   ")
    with pytest.raises(ValueError):
        service.rename(item.id, "\t\n")

    renamed = service.rename(item.id, "Renamed title")

    assert renamed is item
    assert renamed.title == "Renamed title"
    with pytest.raises(KeyError):
        service.rename("missing-task-id", "Another title")

    service.delete(item.id)

    assert service.list() == []
    with pytest.raises(KeyError):
        service.delete("missing-task-id")
