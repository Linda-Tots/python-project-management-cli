from datetime import datetime
import uuid

class BaseEntity:
    """Base class for all entities. Provides id and timestamps."""

    def __init__(self, name, entity_id=None, created_at=None):
        self._id = entity_id or str(uuid.uuid4())[:8]
        self._name = name
        self._created_at = created_at or datetime.now().isoformat()

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not str(value).strip():
            raise ValueError("Name cannot be empty")
        self._name = str(value).strip()

    @property
    def created_at(self):
        return self._created_at

    def to_dict(self):
        return {
            "id": self._id,
            "name": self._name,
            "created_at": self._created_at,
        }

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self._id!r}, name={self._name!r})"