from __future__ import annotations
from dataclasses import dataclass
import uuid

@dataclass
class TaskItem:
    id: str
    title: str
    completed: bool = False

class TaskService:
    def __init__(self) -> None:
        self._items: list[TaskItem] = []

    def add(self, title: str) -> TaskItem:
        item = TaskItem(id=str(uuid.uuid4()), title=title)
        self._items.append(item)
        return item

    def list(self) -> list[TaskItem]:
        return list(self._items)

    def complete(self, task_id: str) -> TaskItem:
        for item in self._items:
            if item.id == task_id:
                item.completed = True
                return item
        raise KeyError(task_id)

    def delete(self, task_id: str) -> None:
        for index, item in enumerate(self._items):
            if item.id == task_id:
                del self._items[index]
                return
        raise KeyError(task_id)
