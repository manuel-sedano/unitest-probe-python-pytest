from src.task_service import TaskItem, TaskService


def test_task_3_1_001_list_returns_added_tasks_in_insertion_order():
    service = TaskService()
    first = service.add("first task")
    second = service.add("second task")
    third = service.add("third task")

    listed = service.list()

    assert listed == [first, second, third]
    assert listed[0] is first
    assert listed[1] is second
    assert listed[2] is third
    assert [item.title for item in listed] == ["first task", "second task", "third task"]
    assert [item.completed for item in listed] == [False, False, False]


def test_task_3_1_002_list_returns_independent_collection_snapshot():
    service = TaskService()
    first = service.add("first task")
    second = service.add("second task")
    snapshot = service.list()

    snapshot.pop()
    snapshot.append(TaskItem(id="not-stored", title="temporary task"))

    assert service.list() == [first, second]
