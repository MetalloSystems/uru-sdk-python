from enum import Enum


class VPNConnectionInfoDpdAction(str, Enum):
    CLEAR = "clear"
    RESTART = "restart"
    TRAP = "trap"

    def __str__(self) -> str:
        return str(self.value)
