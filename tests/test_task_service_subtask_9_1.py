from src.task_service import TaskService


def test_subtask_9_1_add_complete_rename_delete_single_task():
    """GENERATED_TEST_CASE: subtask-9-1 | chained flow updates and removes one task."""
    service = TaskService()

    task = service.add("draft report")

    assert task.id
    assert task.completed is False

    completed_task = service.complete(task.id)

    assert completed_task is task
    assert task.completed is True

    service.rename(task.id, "submit report")

    assert task.id == completed_task.id
    assert task.title == "submit report"
    assert task.completed is True

    service.delete(task.id)

    assert service.list() == []


def test_subtask_9_1_chained_flow_does_not_modify_another_task():
    """GENERATED_TEST_CASE: subtask-9-1 | chained flow targets only its created task."""
    service = TaskService()
    first_task = service.add("first task")
    second_task = service.add("second task")

    service.complete(first_task.id)
    service.rename(first_task.id, "renamed first task")
    service.delete(first_task.id)

    listed_tasks = service.list()

    assert listed_tasks == [second_task]
    assert second_task.id
    assert second_task.title == "second task"
    assert second_task.completed is False
