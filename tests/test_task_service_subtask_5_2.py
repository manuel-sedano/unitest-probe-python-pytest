import pytest

from src.task_service import TaskService


def test_subtask_5_2_1_rename_existing_incomplete_task():
    """subtask-5-2-1: renaming an incomplete task updates its stored title."""
    service = TaskService()
    added = service.add("draft title")

    renamed = service.update_title(added.id, "final title")
    listed = service.list()

    assert renamed.title == "final title"
    assert renamed.completed is False
    assert listed[0].title == "final title"
    assert listed[0].completed is False


def test_subtask_5_2_2_rename_completed_task_preserves_completion():
    """subtask-5-2-2: a title update does not reopen a completed task."""
    service = TaskService()
    added = service.add("before completion")
    service.complete(added.id)

    renamed = service.update_title(added.id, "after completion")

    assert renamed.title == "after completion"
    assert renamed.completed is True


def test_subtask_5_2_3_rename_unknown_task_id_raises_key_error():
    """subtask-5-2-3: unknown IDs follow the complete() KeyError contract."""
    service = TaskService()

    with pytest.raises(KeyError) as error:
        service.update_title("unknown-task-id", "new title")

    assert error.value.args == ("unknown-task-id",)
