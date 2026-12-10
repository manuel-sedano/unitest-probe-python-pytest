import pytest

from src.task_service import TaskService


def test_subtask_4_1_TC_01_complete_existing_task_marks_stored_task_completed():
    """subtask-4-1-TC-01: Complete the task returned by add."""
    service = TaskService()
    added_task = service.add("Finish report")

    completed_task = service.complete(added_task.id)

    assert completed_task is added_task
    assert completed_task.id == added_task.id
    assert completed_task.title == "Finish report"
    assert completed_task.completed is True
    assert service.list()[0].completed is True


def test_subtask_4_1_TC_02_complete_unknown_task_raises_key_error_without_creation():
    """subtask-4-1-TC-02: Unknown IDs fail without adding a task."""
    service = TaskService()
    unknown_id = "unknown-task-id"

    with pytest.raises(KeyError) as exc_info:
        service.complete(unknown_id)

    assert exc_info.value.args == (unknown_id,)
    assert service.list() == []
