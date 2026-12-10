import pytest

from src.task_service import TaskService


def test_subtask_5_1_01_rename_incomplete_task_preserves_id_and_completion():
    """GENERATED_TEST_CASE: subtask-5-1-01 | Rename an existing incomplete task by ID."""
    service = TaskService()
    original = service.add("original title")
    original_id = original.id

    service.updateTitle(original_id, "renamed title")

    stored = service.list()[0]
    assert stored.title == "renamed title"
    assert stored.id == original_id
    assert stored.id
    assert stored.completed is False


def test_subtask_5_1_02_rename_completed_task_preserves_id_and_completion():
    """GENERATED_TEST_CASE: subtask-5-1-02 | Rename an already completed task by ID."""
    service = TaskService()
    original = service.add("original title")
    original_id = original.id
    service.complete(original_id)

    service.updateTitle(original_id, "renamed title")

    stored = service.list()[0]
    assert stored.title == "renamed title"
    assert stored.id == original_id
    assert stored.completed is True


def test_subtask_5_1_03_blank_rename_titles_are_rejected_without_mutation():
    """GENERATED_TEST_CASE: subtask-5-1-03 | Reject blank rename titles."""
    service = TaskService()
    original = service.add("original title")
    original_id = original.id

    for blank_title in ("", "   "):
        with pytest.raises(ValueError):
            service.updateTitle(original_id, blank_title)

        stored = service.list()[0]
        assert stored.title == "original title"
        assert stored.id == original_id
        assert stored.completed is False


def test_subtask_5_1_04_renaming_unknown_task_raises_key_error():
    """GENERATED_TEST_CASE: subtask-5-1-04 | Rename an unknown task ID."""
    service = TaskService()

    with pytest.raises(KeyError):
        service.updateTitle("missing-task-id", "renamed title")
