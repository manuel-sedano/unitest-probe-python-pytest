"""Focused coverage for subtask-1-1 task model basics."""

from src.task_service import TaskItem, TaskService


def test_task_1_1_tc1_task_item_defaults_to_incomplete_when_completed_is_omitted():
    """GENERATED_TEST_CASE: task-1-1.TC1 | TaskItem preserves fields and defaults completed."""
    item = TaskItem(id="task-123", title="Write tests")

    assert item.id == "task-123"
    assert item.title == "Write tests"
    assert item.completed is False


def test_task_1_1_tc2_add_returns_incomplete_task_with_identity_and_title():
    """GENERATED_TEST_CASE: task-1-1.TC2 | TaskService.add creates a default-incomplete task."""
    service = TaskService()

    item = service.add("Write tests")

    assert isinstance(item.id, str)
    assert item.id
    assert item.title == "Write tests"
    assert item.completed is False


def test_task_1_1_tc3_list_contains_the_created_default_incomplete_record():
    """GENERATED_TEST_CASE: task-1-1.TC3 | list returns the created TaskItem record."""
    service = TaskService()

    created = service.add("Write tests")

    listed = service.list()
    assert len(listed) == 1
    assert listed[0] == created
    assert listed[0].id == created.id
    assert listed[0].title == "Write tests"
    assert listed[0].completed is False
