"""Duplicate-title policy tests for subtask-8-1."""

from src.task_service import TaskService


def test_task_8_1_allow_same_title_with_distinct_ids():
    """task-8-1-allow-same-title-with-distinct-ids"""
    service = TaskService()
    title = "Buy groceries"

    first = service.add(title)
    second = service.add(title)

    assert first.title == title
    assert second.title == title
    assert first.id
    assert second.id
    assert first.id != second.id
    assert first.completed is False
    assert second.completed is False


def test_task_8_1_list_retains_same_title_tasks():
    """task-8-1-list-retains-same-title-tasks"""
    service = TaskService()
    title = "Buy groceries"

    first = service.add(title)
    second = service.add(title)

    assert service.list() == [first, second]
