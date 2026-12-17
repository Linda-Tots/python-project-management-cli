from models.base import BaseEntity

class User(BaseEntity):
    """A user who can own projects and be assigned tasks."""

    def __init__(self, name, email, role="member",
                 entity_id=None, created_at=None):
        super().__init__(name, entity_id=entity_id, created_at=created_at)
        self._email = email
        self.role = role

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address")
        self._email = value

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "email": self._email,
            "role": self.role,
        })
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            email=data["email"],
            role=data.get("role", "member"),
            entity_id=data.get("id"),
            created_at=data.get("created_at"),
        )