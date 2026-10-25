from enum import Enum


class NetworkInfoKind(str, Enum):
    MANAGEMENT = "management"
    OVERLAY = "overlay"
    VLAN = "vlan"

    def __str__(self) -> str:
        return str(self.value)
