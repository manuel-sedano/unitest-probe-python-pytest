import pytest

from src.task_service import TaskService


def test_rejects_empty_title_when_adding_task():
    # GENERATED_TEST_CASE: subtask-7-1-create-empty-title | rejects an empty title without storing a task
    service = TaskService()

    with pytest.raises(ValueError):
        service.add("")

    assert service.list() == []


def test_rejects_whitespace_only_titles_when_adding_tasks():
    # GENERATED_TEST_CASE: subtask-7-1-create-whitespace-title | rejects whitespace-only titles without storing tasks
    service = TaskService()

    for title in ("   ", "\t\n"):
        with pytest.raises(ValueError):
            service.add(title)

    assert service.list() == []


def test_rejects_empty_title_when_renaming_task():
    # GENERATED_TEST_CASE: subtask-7-1-rename-empty-title | rejects an empty rename and preserves the title
    service = TaskService()
    task = service.add("original title")

    with pytest.raises(ValueError):
        service.rename(task.id, "")

    assert service.list() == [task]
    assert task.title == "original title"


def test_rejects_whitespace_only_titles_when_renaming_task():
    # GENERATED_TEST_CASE: subtask-7-1-rename-whitespace-title | rejects whitespace-only renames and preserves the title
    service = TaskService()
    task = service.add("original title")

    for title in ("   ", "\t\n"):
        with pytest.raises(ValueError):
            service.rename(task.id, title)
        assert task.title == "original title"

    assert service.list() == [task]
