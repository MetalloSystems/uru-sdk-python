from enum import Enum


class VMFailoverState(str, Enum):
    AWAITING_RETURN = "awaiting_return"
    FAILED = "failed"
    PENDING = "pending"
    RESTARTED = "restarted"
    RESTARTING = "restarting"
    SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)
