from src.task_service import TaskItem, TaskService


def test_subtask_3_1_1_list_returns_tasks_in_insertion_order():
    """GENERATED_TEST_CASE: subtask-3-1-1 | List returns all currently stored tasks in insertion order."""
    service = TaskService()
    first = service.add("first task")
    second = service.add("second task")
    third = service.add("third task")

    assert service.list() == [first, second, third]


def test_subtask_3_1_2_list_returns_independent_snapshot_container():
    """GENERATED_TEST_CASE: subtask-3-1-2 | List result is an independent snapshot list container."""
    service = TaskService()
    first = service.add("first task")
    second = service.add("second task")
    snapshot = service.list()

    snapshot.pop()
    snapshot.append(TaskItem(id="external", title="external task"))

    assert service.list() == [first, second]


def test_subtask_3_1_3_prior_list_is_not_expanded_by_later_additions():
    """GENERATED_TEST_CASE: subtask-3-1-3 | Prior list result is not expanded by later additions."""
    service = TaskService()
    first = service.add("first task")
    second = service.add("second task")
    prior_snapshot = service.list()

    third = service.add("third task")

    assert prior_snapshot == [first, second]
    assert service.list() == [first, second, third]
