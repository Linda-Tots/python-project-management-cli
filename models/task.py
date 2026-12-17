from models.base import BaseEntity

class Task(BaseEntity):
    """A task belonging to a project."""

    def __init__(self, title, description="", status="pending",
                 priority="medium", due_date=None, assignee=None,
                 entity_id=None, created_at=None):
        super().__init__(title, entity_id=entity_id, created_at=created_at)
        self.description = description
        self._status = status
        self.priority = priority
        self.due_date = due_date
        self.assignee = assignee

    @property
    def title(self):
        return self._name

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = ["pending", "in_progress", "completed"]
        if value not in allowed:
            raise ValueError(f"Status must be one of {allowed}")
        self._status = value

    def complete(self):
        self._status = "completed"

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "title": self._name,
            "description": self.description,
            "status": self._status,
            "priority": self.priority,
            "due_date": self.due_date,
            "assignee": self.assignee,
        })
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data.get("title") or data.get("name"),
            description=data.get("description", ""),
            status=data.get("status", "pending"),
            priority=data.get("priority", "medium"),
            due_date=data.get("due_date"),
            assignee=data.get("assignee"),
            entity_id=data.get("id"),
            created_at=data.get("created_at"),
        )