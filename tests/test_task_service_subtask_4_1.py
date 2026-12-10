import pytest

from src.task_service import TaskService


def test_subtask_4_1_01_complete_existing_task_marks_returned_and_stored_item_completed():
    """GENERATED_TEST_CASE: subtask-4-1-01 | Complete an existing task by its generated id."""
    service = TaskService()
    item = service.add("finish report")

    completed_item = service.complete(item.id)

    assert completed_item is item
    assert completed_item.completed is True
    assert service.list() == [item]
    assert service.list()[0].completed is True


def test_subtask_4_1_02_completing_one_task_leaves_other_task_incomplete():
    """GENERATED_TEST_CASE: subtask-4-1-02 | Complete one task without affecting another task."""
    service = TaskService()
    task_to_complete = service.add("finish report")
    other_task = service.add("buy groceries")

    service.complete(task_to_complete.id)

    assert task_to_complete.completed is True
    assert other_task.completed is False


def test_subtask_4_1_03_completing_unknown_id_raises_and_preserves_tasks():
    """GENERATED_TEST_CASE: subtask-4-1-03 | Complete an unknown task id."""
    service = TaskService()
    existing_task = service.add("finish report")

    with pytest.raises(KeyError) as error:
        service.complete("unknown-id")

    assert error.value.args == ("unknown-id",)
    assert service.list() == [existing_task]
    assert existing_task.completed is False
