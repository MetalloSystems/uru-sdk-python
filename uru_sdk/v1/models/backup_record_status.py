from enum import Enum


class BackupRecordStatus(str, Enum):
    CREATING = "creating"
    DELETING = "deleting"
    ERROR = "error"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
