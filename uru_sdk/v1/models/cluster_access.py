from enum import Enum


class ClusterAccess(str, Enum):
    PATH = "path"

    def __str__(self) -> str:
        return str(self.value)
