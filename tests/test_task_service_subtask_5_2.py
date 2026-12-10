import pytest

from src.task_service import TaskService


def test_subtask_5_2_01_rename_updates_returned_and_listed_task_title():
    """GENERATED_TEST_CASE: subtask-5-2-01 | Rename an existing task."""
    service = TaskService()
    original = service.add("draft agenda")
    original_id = original.id

    renamed = service.updateTitle(original_id, "final agenda")

    assert renamed.title == "final agenda"
    assert renamed.id == original_id
    assert renamed.id
    assert service.list() == [renamed]
    assert service.list()[0].title == "final agenda"
    assert service.list()[0].id == original_id


def test_subtask_5_2_02_rename_completed_task_keeps_same_task_and_completion():
    """GENERATED_TEST_CASE: subtask-5-2-02 | Rename preserves completion state."""
    service = TaskService()
    task = service.add("send invoice")
    service.complete(task.id)

    renamed = service.updateTitle(task.id, "send revised invoice")

    assert renamed is task
    assert renamed.id == task.id
    assert renamed.title == "send revised invoice"
    assert renamed.completed is True
    assert service.list() == [task]
    assert service.list()[0].completed is True


def test_subtask_5_2_03_rename_unknown_id_raises_key_error():
    """GENERATED_TEST_CASE: subtask-5-2-03 | Rename unknown ID fails explicitly."""
    service = TaskService()
    unknown_id = "not-a-task"

    with pytest.raises(KeyError) as error:
        service.updateTitle(unknown_id, "replacement title")

    assert error.value.args == (unknown_id,)


def test_subtask_5_2_04_blank_rename_is_rejected_without_changing_title():
    """GENERATED_TEST_CASE: subtask-5-2-04 | Reject blank rename title."""
    service = TaskService()
    task = service.add("keep this title")

    with pytest.raises(ValueError, match="title must not be blank"):
        service.updateTitle(task.id, "   ")

    assert service.list() == [task]
    assert task.title == "keep this title"
    assert service.list()[0].title == "keep this title"
