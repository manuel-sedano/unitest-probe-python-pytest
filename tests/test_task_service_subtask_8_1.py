from src.task_service import TaskService


def test_task_8_1_01_allows_same_non_blank_title_with_distinct_ids():
    """GENERATED_TEST_CASE: task-8-1-01 | Add two tasks with the identical non-blank title."""
    service = TaskService()

    first = service.add("Review report")
    second = service.add("Review report")

    assert first.title == "Review report"
    assert second.title == "Review report"
    assert first.id
    assert second.id
    assert first.id != second.id
    assert service.list() == [first, second]


def test_task_8_1_02_completes_only_addressed_same_title_task_by_id():
    """GENERATED_TEST_CASE: task-8-1-02 | Complete one of two same-title tasks by its ID."""
    service = TaskService()
    first = service.add("Review report")
    second = service.add("Review report")

    completed = service.complete(first.id)

    assert completed is first
    assert first.completed is True
    assert second.completed is False
