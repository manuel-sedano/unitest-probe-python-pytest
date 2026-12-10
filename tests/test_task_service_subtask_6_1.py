import pytest

from src.task_service import TaskService


def test_task_6_1_delete_existing_task():
    """task-6-1-delete-existing-task: deletes only the task matching the exact ID."""
    service = TaskService()
    task_to_delete = service.add("remove me")
    task_to_keep = service.add("keep me")

    service.delete(task_to_delete.id)

    assert service.list() == [task_to_keep]


def test_task_6_1_delete_unknown_id():
    """task-6-1-delete-unknown-id: unknown IDs use the established KeyError contract."""
    service = TaskService()
    unknown_id = "unknown-task-id"

    with pytest.raises(KeyError) as error:
        service.delete(unknown_id)

    assert error.value.args == (unknown_id,)


def test_task_6_1_delete_after_completion():
    """task-6-1-delete-after-completion: completed tasks remain removable by ID."""
    service = TaskService()
    task = service.add("completed then removed")
    service.complete(task.id)

    service.delete(task.id)

    assert task not in service.list()
