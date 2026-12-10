"""Duplicate-title policy tests for subtask-8-2."""

from uuid import UUID

from src.task_service import TaskService


def test_subtask_8_2_01_permits_duplicate_titles_and_preserves_both_tasks():
    """subtask-8-2-01: duplicate non-blank titles are permitted."""
    service = TaskService()
    title = "Buy groceries"

    first = service.add(title)
    second = service.add(title)

    assert first.title == title
    assert second.title == title
    assert first.id
    assert second.id
    assert first.id != second.id
    assert UUID(first.id).version == 4
    assert UUID(second.id).version == 4
    assert first.completed is False
    assert second.completed is False
    assert service.list() == [first, second]
