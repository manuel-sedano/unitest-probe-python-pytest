import pytest

from src.task_service import TaskService


@pytest.mark.parametrize("invalid_title", ["", " \t\n"])
def test_add_rejects_blank_titles_without_storing_a_task(invalid_title: str):
    # GENERATED_TEST_CASE: subtask-7-2-01 | invalid creation titles raise ValueError and leave the service empty
    service = TaskService()

    with pytest.raises(ValueError):
        service.add(invalid_title)

    assert service.list() == []


@pytest.mark.parametrize("invalid_title", ["", " \t\n"])
def test_rename_rejects_blank_titles_without_mutating_the_existing_task(
    invalid_title: str,
):
    # GENERATED_TEST_CASE: subtask-7-2-02 | invalid rename titles raise ValueError and preserve title and completion state
    service = TaskService()
    task = service.add("original title")
    service.complete(task.id)

    with pytest.raises(ValueError):
        service.rename(task.id, invalid_title)

    assert service.list() == [task]
    assert task.title == "original title"
    assert task.completed is True
