import pytest

from src.task_service import TaskService


def test_subtask_9_2_1_chained_add_complete_list_flow():
    """GENERATED_TEST_CASE: subtask-9-2-1 | chained add/complete/list preserves order and only completes the selected task."""
    service = TaskService()
    first_task = service.add("prepare agenda")
    selected_task = service.add("send invitations")
    third_task = service.add("book room")

    completed_task = service.complete(selected_task.id)
    listed_tasks = service.list()

    assert [task.id for task in listed_tasks] == [
        first_task.id,
        selected_task.id,
        third_task.id,
    ]
    assert [task.title for task in listed_tasks] == [
        "prepare agenda",
        "send invitations",
        "book room",
    ]
    assert [task.completed for task in listed_tasks] == [False, True, False]
    assert completed_task is listed_tasks[1]
    assert completed_task.id == selected_task.id


def test_subtask_9_2_2_unknown_completion_preserves_collection_and_service_usability():
    """GENERATED_TEST_CASE: subtask-9-2-2 | failed unknown-ID completion preserves tasks and later valid completion works."""
    service = TaskService()
    task = service.add("review pull request")

    with pytest.raises(KeyError):
        service.complete("unknown-task-id")

    listed_tasks = service.list()

    assert listed_tasks == [task]
    assert listed_tasks[0].title == "review pull request"
    assert listed_tasks[0].completed is False

    completed_task = service.complete(task.id)

    assert completed_task is task
    assert service.list()[0].completed is True
