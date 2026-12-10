import pytest

from src.task_service import TaskItem, TaskService


def test_task_1_subtask_1_2_01_add_returns_new_incomplete_task_with_unique_id():
    """task-1-subtask-1-2-01: valid additions create independent task IDs."""
    service = TaskService()

    item = service.add("demo")
    other_item = service.add("another demo")

    assert isinstance(item, TaskItem)
    assert isinstance(item.id, str)
    assert item.id
    assert item.title == "demo"
    assert item.completed is False
    assert item.id != other_item.id


def test_task_1_subtask_1_2_02_list_is_in_insertion_order_and_returns_a_copy():
    """task-1-subtask-1-2-02: callers cannot mutate the backing collection."""
    service = TaskService()
    first = service.add("first")
    second = service.add("second")

    returned_items = service.list()
    returned_items.pop()

    assert service.list() == [first, second]


def test_task_1_subtask_1_2_03_complete_marks_only_the_matching_task():
    """task-1-subtask-1-2-03: completion persists for the selected task."""
    service = TaskService()
    task_to_complete = service.add("complete me")
    untouched_task = service.add("leave me")

    completed_task = service.complete(task_to_complete.id)

    assert completed_task is task_to_complete
    assert completed_task.completed is True
    assert service.list() == [task_to_complete, untouched_task]
    assert service.list()[0].completed is True
    assert service.list()[1].completed is False


def test_task_1_subtask_1_2_04_complete_unknown_id_raises_and_preserves_tasks():
    """task-1-subtask-1-2-04: an absent completion target is explicit."""
    service = TaskService()
    existing_task = service.add("existing")

    with pytest.raises(KeyError) as error:
        service.complete("missing-id")

    assert error.value.args == ("missing-id",)
    assert service.list() == [existing_task]
    assert existing_task.completed is False


def test_task_1_subtask_1_2_05_rename_updates_target_and_rejects_unknown_id():
    """task-1-subtask-1-2-05: rename is limited to its requested ID."""
    service = TaskService()
    task_to_rename = service.add("before")
    untouched_task = service.add("unchanged")

    renamed_task = service.rename(task_to_rename.id, "after")

    assert renamed_task is task_to_rename
    assert renamed_task.title == "after"
    assert service.list() == [task_to_rename, untouched_task]
    assert untouched_task.title == "unchanged"
    with pytest.raises(KeyError) as error:
        service.rename("missing-id", "new title")
    assert error.value.args == ("missing-id",)


def test_task_1_subtask_1_2_06_delete_removes_target_and_rejects_unknown_id():
    """task-1-subtask-1-2-06: deletion is limited to its requested ID."""
    service = TaskService()
    task_to_delete = service.add("remove")
    retained_task = service.add("retain")

    service.delete(task_to_delete.id)

    assert service.list() == [retained_task]
    with pytest.raises(KeyError) as error:
        service.delete("missing-id")
    assert error.value.args == ("missing-id",)
    assert service.list() == [retained_task]


def test_task_1_subtask_1_2_07_blank_titles_are_rejected_without_mutation():
    """task-1-subtask-1-2-07: create and rename require non-blank titles."""
    service = TaskService()
    existing_task = service.add("original")

    for blank_title in ("", "   "):
        with pytest.raises(ValueError):
            service.add(blank_title)

        with pytest.raises(ValueError):
            service.rename(existing_task.id, blank_title)

    assert service.list() == [existing_task]
    assert existing_task.title == "original"
