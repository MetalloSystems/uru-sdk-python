from enum import Enum


class NodeTEPInfoState(str, Enum):
    ACTIVE = "active"
    FAILED = "failed"
    MANAGEMENT = "management"
    NOT_ATTACHED = "not_attached"
    PENDING = "pending"
    UNREACHABLE = "unreachable"

    def __str__(self) -> str:
        return str(self.value)
