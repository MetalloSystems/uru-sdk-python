from enum import Enum


class HostDiskStatus(str, Enum):
    AVAILABLE = "available"
    HAS_DATA = "has_data"
    IN_USE = "in_use"

    def __str__(self) -> str:
        return str(self.value)
