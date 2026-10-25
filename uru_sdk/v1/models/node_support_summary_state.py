from enum import Enum


class NodeSupportSummaryState(str, Enum):
    CONNECTING = "connecting"
    GRANTED = "granted"
    PENDING = "pending"
    STARTING = "starting"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
