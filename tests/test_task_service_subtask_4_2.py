import pytest

from src.task_service import TaskService


def test_complete_existing_task_persists_completion_state():
    """subtask-4-2-01: Completing a stored task returns and persists that task."""
    service = TaskService()
    item = service.add("Pay electricity bill")

    completed_item = service.complete(item.id)

    assert completed_item is item
    assert completed_item.completed is True
    assert service.list() == [item]
    assert service.list()[0].completed is True


def test_complete_unknown_task_id_raises_key_error_with_requested_id():
    """subtask-4-2-02: Completing an absent ID fails explicitly with that ID."""
    service = TaskService()
    unknown_id = "missing-task-id"

    with pytest.raises(KeyError) as exc_info:
        service.complete(unknown_id)

    assert exc_info.value.args == (unknown_id,)
