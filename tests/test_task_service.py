from src.task_service import TaskService

def test_add_and_list():
    service = TaskService()
    item = service.add("demo")
    assert item.title == "demo"
    assert service.list() == [item]
