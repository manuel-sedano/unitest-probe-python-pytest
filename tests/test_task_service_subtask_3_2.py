from src.task_service import TaskService


def test_subtask_3_2_1_new_service_lists_no_tasks():
    """GENERATED_TEST_CASE: subtask-3-2-1 | A new service lists an empty task collection."""
    service = TaskService()

    assert service.list() == []


def test_subtask_3_2_2_list_has_added_count_and_stable_title_order():
    """GENERATED_TEST_CASE: subtask-3-2-2 | Listing N added tasks retains their count and add order."""
    service = TaskService()
    titles = ["write proposal", "review feedback", "send update", "archive notes"]

    added_items = [service.add(title) for title in titles]
    listed_items = service.list()

    assert len(listed_items) == len(titles)
    assert listed_items == added_items
    assert [item.title for item in listed_items] == titles
