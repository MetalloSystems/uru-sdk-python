from enum import Enum


class HASettingsUpdateIsolationResponse(str, Enum):
    POWER_OFF = "power_off"
    SHUTDOWN = "shutdown"

    def __str__(self) -> str:
        return str(self.value)
