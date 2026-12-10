import pytest

from src.task_service import TaskService


def test_subtask_6_2_01_delete_existing_task_shrinks_list_and_preserves_order():
    """subtask-6-2-01: deleting an existing task leaves undeleted tasks in order."""
    service = TaskService()
    task_to_delete = service.add("delete me")
    task_to_keep = service.add("keep me")

    service.delete(task_to_delete.id)

    remaining_tasks = service.list()
    assert len(remaining_tasks) == 1
    assert remaining_tasks == [task_to_keep]


def test_subtask_6_2_02_delete_unknown_task_raises_and_preserves_list():
    """subtask-6-2-02: an unknown task ID raises KeyError without changing tasks."""
    service = TaskService()
    existing_task = service.add("existing task")
    unknown_id = "unknown-task-id"

    with pytest.raises(KeyError) as error:
        service.delete(unknown_id)

    assert error.value.args == (unknown_id,)
    assert service.list() == [existing_task]
