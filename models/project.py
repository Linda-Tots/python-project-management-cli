from models.base import BaseEntity
from models.task import Task

class Project(BaseEntity):
    """A project containing tasks."""

    def __init__(self, name, description="", owner=None,
                 tasks=None, entity_id=None, created_at=None):
        super().__init__(name, entity_id=entity_id, created_at=created_at)
        self.description = description
        self.owner = owner
        self._tasks = tasks or []

    @property
    def tasks(self):
        return list(self._tasks)

    def add_task(self, task):
        if not isinstance(task, Task):
            raise TypeError("Only Task objects can be added")
        self._tasks.append(task)
        return task

    def remove_task(self, task_id):
        self._tasks = [t for t in self._tasks if t.id != task_id]

    def get_task(self, task_id):
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def progress(self):
        if not self._tasks:
            return 0
        done = sum(1 for t in self._tasks if t.status == "completed")
        return round(done / len(self._tasks) * 100)

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "description": self.description,
            "owner": self.owner,
            "tasks": [t.to_dict() for t in self._tasks],
        })
        return data

    @classmethod
    def from_dict(cls, data):
        tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
        return cls(
            name=data["name"],
            description=data.get("description", ""),
            owner=data.get("owner"),
            tasks=tasks,
            entity_id=data.get("id"),
            created_at=data.get("created_at"),
        )