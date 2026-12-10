"""Task-domain service tests kept in pytest's configured tests package."""

from pathlib import Path

import pytest

from src.task_service import TaskService


def test_subtask_10_1_01_task_service_test_module_uses_configured_pytest_location():
    """GENERATED_TEST_CASE: subtask-10-1-01 | task service is imported from src."""
    assert Path(__file__).parent.name == "tests"
    assert Path(__file__).name == "test_task_service.py"
    assert TaskService.__module__ == "src.task_service"


def test_subtask_10_1_02_add_and_list_preserves_task_defaults_and_order():
    """GENERATED_TEST_CASE: subtask-10-1-02 | add and list task items."""
    service = TaskService()

    first = service.add("Plan trip")
    second = service.add("Buy tickets")

    assert first.id
    assert first.title == "Plan trip"
    assert first.completed is False
    assert service.list() == [first, second]


def test_subtask_10_1_03_complete_known_task_and_reject_unknown_without_state_change():
    """GENERATED_TEST_CASE: subtask-10-1-03 | complete known task and reject unknown ID."""
    service = TaskService()
    task = service.add("Plan trip")
    unrelated = service.add("Buy tickets")

    completed = service.complete(task.id)

    assert completed is task
    assert completed.completed is True
    with pytest.raises(KeyError):
        service.complete("missing-task")
    assert service.list() == [task, unrelated]
    assert unrelated.completed is False


def test_subtask_10_1_04_rename_and_delete_targeted_task_and_reject_unknown_ids():
    """GENERATED_TEST_CASE: subtask-10-1-04 | rename/delete by ID."""
    service = TaskService()
    task = service.add("Plan trip")
    unaffected = service.add("Buy tickets")

    renamed = service.rename(task.id, "Plan annual trip")

    assert renamed.title == "Plan annual trip"
    assert unaffected.title == "Buy tickets"
    deleted = service.delete(task.id)
    assert deleted is renamed
    assert service.list() == [unaffected]
    with pytest.raises(KeyError):
        service.rename("missing-task", "New title")
    with pytest.raises(KeyError):
        service.delete("missing-task")


def test_subtask_10_1_05_reject_blank_titles_for_creation_and_rename():
    """GENERATED_TEST_CASE: subtask-10-1-05 | reject empty and whitespace titles."""
    service = TaskService()
    task = service.add("Valid title")

    for blank_title in ("", "   "):
        with pytest.raises(ValueError):
            service.add(blank_title)
        with pytest.raises(ValueError):
            service.rename(task.id, blank_title)

    assert service.list() == [task]
    assert task.title == "Valid title"
