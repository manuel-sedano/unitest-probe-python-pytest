import pytest

from src.task_service import TaskService


def test_subtask_9_2_01_chained_task_lifecycle():
    """subtask-9-2-01: a completed task remains completed through rename."""
    service = TaskService()

    created = service.add("Prepare presentation")
    assert created.id
    assert created.completed is False

    service.complete(created.id)
    renamed = service.rename(created.id, "Deliver presentation")

    assert renamed.id == created.id
    assert renamed.title == "Deliver presentation"
    assert renamed.completed is True

    service.delete(created.id)
    assert service.list() == []


def test_subtask_9_2_02_unknown_id_failure_preserves_collection():
    """subtask-9-2-02: an unknown-id operation leaves all stored tasks intact."""
    service = TaskService()
    first = service.add("Book venue")
    second = service.add("Invite attendees")
    third = service.add("Send agenda")
    service.complete(second.id)

    before_failure = service.list()
    expected_snapshot = [
        (task.id, task.title, task.completed) for task in before_failure
    ]

    unknown_id = "unknown-task-id"
    with pytest.raises(KeyError) as error:
        service.delete(unknown_id)

    assert error.value.args == (unknown_id,)
    after_failure = service.list()
    assert len(after_failure) == len(before_failure)
    assert [
        (task.id, task.title, task.completed) for task in after_failure
    ] == expected_snapshot
    assert [task.id for task in after_failure] == [first.id, second.id, third.id]
