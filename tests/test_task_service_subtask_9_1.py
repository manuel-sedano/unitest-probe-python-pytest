import pytest

from src.task_service import TaskService


def test_subtask_9_1_chain_success():
    """subtask-9-1-chain-success"""
    service = TaskService()

    created = service.add("Write report")
    assert created.id
    assert created.completed is False

    completed = service.complete(created.id)
    assert completed.id == created.id
    assert completed.completed is True

    renamed = service.rename(created.id, "Submit report")
    assert renamed.id == created.id
    assert renamed.title == "Submit report"
    assert renamed.completed is True

    service.delete(created.id)
    assert service.list() == []


def test_subtask_9_1_chain_state_observability():
    """subtask-9-1-chain-state-observability"""
    service = TaskService()

    created = service.add("Draft proposal")
    after_add = service.list()
    assert len(after_add) == 1
    assert after_add[0].id == created.id
    assert after_add[0].completed is False

    service.complete(created.id)
    after_complete = service.list()
    assert len(after_complete) == 1
    assert after_complete[0].id == created.id
    assert after_complete[0].completed is True

    service.rename(created.id, "Send proposal")
    after_rename = service.list()
    assert len(after_rename) == 1
    assert after_rename[0].id == created.id
    assert after_rename[0].completed is True
    assert after_rename[0].title == "Send proposal"


def test_subtask_9_1_chain_terminal_unknown_id():
    """subtask-9-1-chain-terminal-unknown-id"""
    service = TaskService()
    task_id = service.add("Archive document").id
    service.complete(task_id)
    service.rename(task_id, "Archive final document")
    service.delete(task_id)

    operations = (
        lambda: service.complete(task_id),
        lambda: service.rename(task_id, "Should not rename"),
        lambda: service.delete(task_id),
    )
    for operation in operations:
        with pytest.raises(KeyError) as error:
            operation()
        assert error.value.args == (task_id,)


def test_subtask_9_1_rename_blank_title():
    """subtask-9-1-rename-blank-title"""
    service = TaskService()
    task_id = service.add("Keep this title").id
    service.complete(task_id)

    for blank_title in ("", "   ", "\t\n"):
        with pytest.raises(ValueError):
            service.rename(task_id, blank_title)

        tasks = service.list()
        assert len(tasks) == 1
        assert tasks[0].title == "Keep this title"
        assert tasks[0].completed is True
