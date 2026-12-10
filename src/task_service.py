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

    @staticmethod
    def _validate_title(title: str) -> None:
        if not title.strip():
            raise ValueError("Task title must not be blank")

    def add(self, title: str) -> TaskItem:
        self._validate_title(title)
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

    def rename(self, task_id: str, title: str) -> TaskItem:
        self._validate_title(title)
        for item in self._items:
            if item.id == task_id:
                item.title = title
                return item
        raise KeyError(task_id)

    def delete(self, task_id: str) -> None:
        for index, item in enumerate(self._items):
            if item.id == task_id:
                del self._items[index]
                return
        raise KeyError(task_id)
