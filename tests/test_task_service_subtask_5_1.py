import pytest

from src.task_service import TaskService


def test_subtask_5_1_01_renames_existing_task_by_id():
    service = TaskService()
    added = service.add("original title")
    original_id = added.id

    updated = service.update_title(original_id, "renamed title")

    assert updated.title == "renamed title"
    assert updated.id == original_id
    assert updated.id
    assert service.list() == [updated]
    assert service.list()[0].title == "renamed title"
    assert service.list()[0].id == original_id


def test_subtask_5_1_02_preserves_completion_state_during_title_update():
    service = TaskService()
    added = service.add("original title")
    completed = service.complete(added.id)

    updated = service.update_title(added.id, "renamed title")

    assert completed.completed is True
    assert updated.completed is True
    assert updated.id == added.id
    assert updated.title == "renamed title"


def test_subtask_5_1_03_rejects_title_update_for_unknown_id():
    service = TaskService()

    with pytest.raises(KeyError) as error:
        service.update_title("missing-task-id", "renamed title")

    assert error.value.args == ("missing-task-id",)


def test_subtask_5_1_04_rejects_blank_titles_without_mutating_task():
    service = TaskService()
    added = service.add("original title")
    completed = service.complete(added.id)
    original_id = completed.id

    for blank_title in ("", "   \t\n"):
        with pytest.raises(ValueError):
            service.update_title(original_id, blank_title)

        stored = service.list()[0]
        assert stored.title == "original title"
        assert stored.id == original_id
        assert stored.completed is True
