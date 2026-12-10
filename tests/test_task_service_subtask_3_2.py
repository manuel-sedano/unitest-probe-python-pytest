from src.task_service import TaskService


def test_subtask_3_2_1_new_service_lists_no_tasks():
    """subtask-3-2-1: A newly constructed service lists no tasks."""
    service = TaskService()

    listed = service.list()

    assert listed == []
    assert len(listed) == 0


def test_subtask_3_2_2_list_preserves_order_and_size_after_multiple_adds():
    """subtask-3-2-2: Listing multiple additions preserves their order and size."""
    service = TaskService()
    titles = ["plan sprint", "write documentation", "review pull request", "deploy release"]

    added = [service.add(title) for title in titles]
    listed = service.list()

    assert len(listed) == len(titles)
    assert listed == added
    assert all(listed[index] is added[index] for index in range(len(added)))
    assert [task.title for task in listed] == titles
