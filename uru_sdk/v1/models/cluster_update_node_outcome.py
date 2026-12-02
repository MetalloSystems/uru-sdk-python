from enum import Enum


class ClusterUpdateNodeOutcome(str, Enum):
    PENDING = "pending"
    SKIPPED = "skipped"
    UPDATED = "updated"

    def __str__(self) -> str:
        return str(self.value)
