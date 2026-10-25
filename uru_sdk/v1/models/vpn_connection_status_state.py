from enum import Enum


class VPNConnectionStatusState(str, Enum):
    CONNECTING = "connecting"
    DISABLED = "disabled"
    DOWN = "down"
    ESTABLISHED = "established"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
