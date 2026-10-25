from enum import Enum


class AuditEntryOutcome(str, Enum):
    FAILED = "failed"
    REQUESTED = "requested"
    SUCCEEDED = "succeeded"

    def __str__(self) -> str:
        return str(self.value)
