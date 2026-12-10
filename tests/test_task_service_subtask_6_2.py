import pytest

from src.task_service import TaskService


def test_subtask_6_2_1_delete_existing_task_shrinks_list_to_untouched_task():
    """GENERATED_TEST_CASE: subtask-6-2-1 | Delete an existing task from a multi-task service."""
    service = TaskService()
    task_to_delete = service.add("remove me")
    untouched_task = service.add("keep me")

    assert len(service.list()) == 2

    service.delete(task_to_delete.id)

    remaining_tasks = service.list()
    assert len(remaining_tasks) == 1
    assert remaining_tasks == [untouched_task]


def test_subtask_6_2_2_delete_unknown_task_id_raises_key_error():
    """GENERATED_TEST_CASE: subtask-6-2-2 | Delete an unknown task ID."""
    service = TaskService()
    unknown_id = "never-added-task-id"

    with pytest.raises(KeyError, match=unknown_id):
        service.delete(unknown_id)
