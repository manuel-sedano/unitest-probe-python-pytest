"""Placement and behavior coverage for subtask-10-1."""

from pathlib import Path
import tomllib

import pytest

from src.task_service import TaskService


def test_subtask_10_1_01_task_service_tests_follow_pytest_discovery_and_import_convention():
    """subtask-10-1-01: task tests live in pytest's configured tests directory."""
    project_root = Path(__file__).resolve().parents[1]
    with (project_root / "pyproject.toml").open("rb") as pyproject:
        pytest_config = tomllib.load(pyproject)["tool"]["pytest"]["ini_options"]

    assert Path(__file__).parent.name in pytest_config["testpaths"]
    assert TaskService.__module__ == "src.task_service"


def test_subtask_10_1_02_add_creates_incomplete_task_that_is_listed():
    """subtask-10-1-02: added tasks retain their state and are listed."""
    service = TaskService()

    item = service.add("Buy groceries")

    assert item.id
    assert item.title == "Buy groceries"
    assert item.completed is False
    assert service.list() == [item]


def test_subtask_10_1_03_complete_marks_known_task_and_rejects_unknown_id():
    """subtask-10-1-03: completion updates known IDs and rejects unknown IDs."""
    service = TaskService()
    item = service.add("Pay bill")

    completed = service.complete(item.id)

    assert completed is item
    assert completed.completed is True
    assert service.list() == [item]
    with pytest.raises(KeyError):
        service.complete("unknown-task-id")
