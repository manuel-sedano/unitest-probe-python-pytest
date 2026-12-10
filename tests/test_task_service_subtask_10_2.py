"""Focused task-service coverage for subtask-10-2."""

import subprocess
import sys
import uuid
from pathlib import Path

import pytest

from src.task_service import TaskService


def test_task_10_2_01_task_service_module_runs_with_pytest():
    """task-10-2-01: The native pytest command executes the task-service module."""
    repository_root = Path(__file__).resolve().parents[1]

    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/test_task_service.py"],
        cwd=repository_root,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "1 passed" in result.stdout


def test_task_10_2_02_create_and_list_a_task():
    """task-10-2-02: Created tasks have the required defaults and are listed."""
    service = TaskService()

    task = service.add("Write tests")

    assert isinstance(task.id, str)
    assert task.id
    assert str(uuid.UUID(task.id)) == task.id
    assert task.title == "Write tests"
    assert task.completed is False
    assert service.list() == [task]


def test_task_10_2_03_complete_known_and_unknown_task():
    """task-10-2-03: Completing known tasks succeeds and unknown IDs fail."""
    service = TaskService()
    task = service.add("Write tests")

    completed_task = service.complete(task.id)

    assert completed_task is task
    assert completed_task.completed is True
    with pytest.raises(KeyError):
        service.complete("missing-task-id")


@pytest.mark.parametrize("blank_title", ["", "   ", "\t\n"])
def test_task_10_2_04_reject_blank_titles_on_create(blank_title: str):
    """task-10-2-04: Creation explicitly rejects blank or whitespace titles."""
    service = TaskService()

    with pytest.raises(ValueError):
        service.add(blank_title)


def test_task_10_2_05_rename_and_delete_by_id():
    """task-10-2-05: Rename/delete affect only their requested known task."""
    service = TaskService()
    selected_task = service.add("Selected")
    untouched_task = service.add("Untouched")

    renamed_task = service.rename(selected_task.id, "Renamed")

    assert renamed_task is selected_task
    assert selected_task.title == "Renamed"
    assert untouched_task.title == "Untouched"

    deleted_task = service.delete(selected_task.id)

    assert deleted_task is selected_task
    assert service.list() == [untouched_task]
    with pytest.raises(KeyError):
        service.rename("missing-task-id", "New title")
    with pytest.raises(KeyError):
        service.delete("missing-task-id")


@pytest.mark.parametrize("blank_title", ["", "   ", "\t\n"])
def test_task_10_2_06_reject_blank_titles_on_rename_without_mutation(blank_title: str):
    """task-10-2-06: Failed blank renames preserve the existing title."""
    service = TaskService()
    task = service.add("Original title")

    with pytest.raises(ValueError):
        service.rename(task.id, blank_title)

    assert task.title == "Original title"
