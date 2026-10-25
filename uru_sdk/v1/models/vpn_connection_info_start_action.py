from enum import Enum


class VPNConnectionInfoStartAction(str, Enum):
    RESPOND = "respond"
    START = "start"

    def __str__(self) -> str:
        return str(self.value)
