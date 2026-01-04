
from dataclasses import dataclass
from datetime import datetime, timedelta

@dataclass
class CreatorPermission:
    granted: bool = False
    expires_at: datetime | None = None

    def is_valid(self) -> bool:
        if not self.granted:
            return False
        if self.expires_at and datetime.utcnow() > self.expires_at:
            self.granted = False
            return False
        return True

class PermissionManager:
    def __init__(self):
        self.permission = CreatorPermission()

    def grant(self, minutes: int = 10):
        self.permission.granted = True
        self.permission.expires_at = datetime.utcnow() + timedelta(minutes=minutes)

    def revoke(self):
        self.permission.granted = False
        self.permission.expires_at = None

    def check(self) -> bool:
        return self.permission.is_valid()

permission_manager = PermissionManager()
