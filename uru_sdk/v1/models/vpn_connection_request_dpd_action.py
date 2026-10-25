from enum import Enum


class VPNConnectionRequestDpdAction(str, Enum):
    CLEAR = "clear"
    RESTART = "restart"
    TRAP = "trap"

    def __str__(self) -> str:
        return str(self.value)
