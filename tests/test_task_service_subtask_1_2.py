import pytest

from src.task_service import TaskService


def test_subtask_1_2_01_add_returns_new_incomplete_task_with_id():
    """GENERATED_TEST_CASE: subtask-1-2-01 | Create a task through TaskService.add."""
    service = TaskService()

    item = service.add("Plan trip")

    assert isinstance(item.id, str)
    assert item.id
    assert item.title == "Plan trip"
    assert item.completed is False


def test_subtask_1_2_02_list_returns_tasks_in_creation_order_for_service():
    """GENERATED_TEST_CASE: subtask-1-2-02 | List tasks owned by a service instance."""
    service = TaskService()
    first = service.add("First")
    second = service.add("Second")

    assert service.list() == [first, second]


def test_subtask_1_2_03_complete_marks_matching_task_and_persists_it():
    """GENERATED_TEST_CASE: subtask-1-2-03 | Complete an existing task by ID."""
    service = TaskService()
    item = service.add("Finish report")

    completed = service.complete(item.id)

    assert completed is item
    assert completed.completed is True
    assert service.list() == [item]
    assert service.list()[0].completed is True


def test_subtask_1_2_04_complete_unknown_id_raises_without_mutating_collection():
    """GENERATED_TEST_CASE: subtask-1-2-04 | Complete an unknown task ID."""
    service = TaskService()
    existing = service.add("Keep unchanged")

    with pytest.raises(KeyError) as error:
        service.complete("unknown-task-id")

    assert error.value.args == ("unknown-task-id",)
    assert service.list() == [existing]
    assert existing.completed is False


def test_subtask_1_2_05_rename_updates_task_and_preserves_id_and_completion():
    """GENERATED_TEST_CASE: subtask-1-2-05 | Rename an existing task by ID."""
    service = TaskService()
    item = service.add("Original title")
    item_id = item.id
    service.complete(item_id)

    renamed = service.rename(item_id, "Renamed title")

    assert renamed is item
    assert renamed.id == item_id
    assert renamed.title == "Renamed title"
    assert renamed.completed is True


def test_subtask_1_2_06_rename_unknown_id_raises_key_error():
    """GENERATED_TEST_CASE: subtask-1-2-06 | Rename an unknown task ID."""
    service = TaskService()

    with pytest.raises(KeyError) as error:
        service.rename("unknown-task-id", "Valid title")

    assert error.value.args == ("unknown-task-id",)


def test_subtask_1_2_07_delete_removes_only_matching_task():
    """GENERATED_TEST_CASE: subtask-1-2-07 | Delete an existing task by ID."""
    service = TaskService()
    retained = service.add("Retained")
    removed = service.add("Removed")

    service.delete(removed.id)

    assert service.list() == [retained]
    assert removed not in service.list()


def test_subtask_1_2_08_delete_unknown_id_raises_without_mutating_collection():
    """GENERATED_TEST_CASE: subtask-1-2-08 | Delete an unknown task ID."""
    service = TaskService()
    existing = service.add("Keep unchanged")

    with pytest.raises(KeyError) as error:
        service.delete("unknown-task-id")

    assert error.value.args == ("unknown-task-id",)
    assert service.list() == [existing]


def test_subtask_1_2_09_blank_titles_are_rejected_without_mutating_tasks():
    """GENERATED_TEST_CASE: subtask-1-2-09 | Reject blank titles during creation and rename."""
    service = TaskService()
    existing = service.add("Original title")

    for blank_title in ("", "   "):
        with pytest.raises(ValueError):
            service.add(blank_title)

        with pytest.raises(ValueError):
            service.rename(existing.id, blank_title)

    assert service.list() == [existing]
    assert existing.title == "Original title"
