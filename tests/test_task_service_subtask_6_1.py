import pytest

from src.task_service import TaskService


def test_subtask_6_1_T1_deletes_existing_task_by_id():
    """GENERATED_TEST_CASE: subtask-6-1-T1 | Delete an existing task by its generated ID."""
    service = TaskService()
    task_to_delete = service.add("remove me")
    remaining_task = service.add("keep me")

    service.delete(task_to_delete.id)

    assert task_to_delete not in service.list()
    assert service.list() == [remaining_task]
    assert remaining_task.title == "keep me"
    assert remaining_task.completed is False


def test_subtask_6_1_T2_raises_key_error_for_unknown_task_id():
    """GENERATED_TEST_CASE: subtask-6-1-T2 | Delete an unknown task ID."""
    service = TaskService()
    unknown_id = "unknown-task-id"

    with pytest.raises(KeyError, match=unknown_id):
        service.delete(unknown_id)
