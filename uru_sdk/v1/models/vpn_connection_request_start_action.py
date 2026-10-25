from enum import Enum


class VPNConnectionRequestStartAction(str, Enum):
    RESPOND = "respond"
    START = "start"

    def __str__(self) -> str:
        return str(self.value)
