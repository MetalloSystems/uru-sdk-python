from enum import Enum


class RoleInfoScopeKindsItem(str, Enum):
    CLUSTER = "cluster"
    FLEET = "fleet"
    FOLDER = "folder"

    def __str__(self) -> str:
        return str(self.value)
