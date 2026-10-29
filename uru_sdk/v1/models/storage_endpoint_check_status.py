from enum import Enum


class StorageEndpointCheckStatus(str, Enum):
    FAILED = "failed"
    OK = "ok"
    SKIPPED = "skipped"
    WARNING = "warning"

    def __str__(self) -> str:
        return str(self.value)
