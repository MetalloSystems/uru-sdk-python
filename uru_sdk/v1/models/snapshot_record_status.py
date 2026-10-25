from enum import Enum


class SnapshotRecordStatus(str, Enum):
    CREATING = "creating"
    DELETING = "deleting"
    ERROR = "error"
    READY = "ready"
    REVERTING = "reverting"

    def __str__(self) -> str:
        return str(self.value)
