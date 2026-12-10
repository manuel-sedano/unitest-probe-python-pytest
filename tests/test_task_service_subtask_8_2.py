from src.task_service import TaskService


def test_subtask_8_2_1_allows_duplicate_non_blank_titles_as_new_incomplete_tasks():
    """GENERATED_TEST_CASE: subtask-8-2-1 | Add the same non-blank title twice."""
    service = TaskService()

    first = service.add("Review report")
    second = service.add("Review report")

    assert first.title == "Review report"
    assert second.title == "Review report"
    assert first.completed is False
    assert second.completed is False
    assert first.id
    assert second.id
    assert first.id != second.id


def test_subtask_8_2_2_lists_both_duplicate_title_tasks_in_insertion_order():
    """GENERATED_TEST_CASE: subtask-8-2-2 | List tasks after adding two tasks with the same title."""
    service = TaskService()

    first = service.add("Review report")
    second = service.add("Review report")

    tasks = service.list()

    assert len(tasks) == 2
    assert tasks[0] is first
    assert tasks[1] is second
    assert [task.title for task in tasks] == ["Review report", "Review report"]
