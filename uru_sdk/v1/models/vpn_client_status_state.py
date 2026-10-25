from enum import Enum


class VPNClientStatusState(str, Enum):
    CONNECTED = "connected"
    DISABLED = "disabled"
    IDLE = "idle"
    NEVER = "never"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
