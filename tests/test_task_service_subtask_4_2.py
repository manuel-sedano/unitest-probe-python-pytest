import pytest

from src.task_service import TaskService


def test_subtask_4_2_1_complete_existing_task_marks_returned_and_listed_item_completed():
    """GENERATED_TEST_CASE: subtask-4-2-1 | Complete an existing task."""
    service = TaskService()
    original_item = service.add("finish report")

    completed_item = service.complete(original_item.id)

    assert completed_item.id == original_item.id
    assert completed_item.title == "finish report"
    assert completed_item.completed is True

    listed_item = service.list()[0]
    assert listed_item.id == original_item.id
    assert listed_item.title == "finish report"
    assert listed_item.completed is True


def test_subtask_4_2_2_complete_unknown_task_id_raises_key_error_with_id_argument():
    """GENERATED_TEST_CASE: subtask-4-2-2 | Complete an unknown task ID."""
    service = TaskService()
    unknown_task_id = "unknown-task-id"

    with pytest.raises(KeyError) as error:
        service.complete(unknown_task_id)

    assert error.value.args == (unknown_task_id,)
