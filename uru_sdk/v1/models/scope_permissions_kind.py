from enum import Enum


class ScopePermissionsKind(str, Enum):
    CLUSTER = "cluster"
    FLEET = "fleet"
    FOLDER = "folder"

    def __str__(self) -> str:
        return str(self.value)
