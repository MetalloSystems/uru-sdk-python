from enum import Enum


class NodeSupportState(str, Enum):
    CONNECTING = "connecting"
    GRANTED = "granted"
    OFF = "off"
    PENDING = "pending"
    STARTING = "starting"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
