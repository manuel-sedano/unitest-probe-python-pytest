"""Unit tests for subtask-1-1 task model defaults and identities."""

from src.task_service import TaskItem, TaskService


def test_subtask_1_1_01_task_item_defaults_completed_to_false() -> None:
    """subtask-1-1-01: Explicit id and title are retained with false completion."""
    item = TaskItem(id="task-123", title="Plan release")

    assert item.id == "task-123"
    assert item.title == "Plan release"
    assert item.completed is False


def test_subtask_1_1_02_add_returns_task_with_generated_identity_and_default_completion() -> None:
    """subtask-1-1-02: Adding a task generates its identity and default state."""
    service = TaskService()

    item = service.add("Write tests")

    assert isinstance(item.id, str)
    assert item.id
    assert item.title == "Write tests"
    assert item.completed is False


def test_subtask_1_1_03_added_tasks_receive_distinct_non_empty_defaulted_identities() -> None:
    """subtask-1-1-03: Multiple added tasks have distinct defaulted records."""
    service = TaskService()

    first = service.add("First task")
    second = service.add("Second task")

    assert first.id
    assert second.id
    assert first.id != second.id
    assert first.completed is False
    assert second.completed is False
