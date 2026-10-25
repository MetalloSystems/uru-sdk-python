from enum import Enum


class GetBalancerStatus(str, Enum):
    APPLIED = "applied"
    DISMISSED = "dismissed"
    FAILED = "failed"
    PENDING = "pending"
    SUPERSEDED = "superseded"

    def __str__(self) -> str:
        return str(self.value)
