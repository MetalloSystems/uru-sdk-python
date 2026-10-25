from enum import Enum


class CreateNetworkRequestKind(str, Enum):
    OVERLAY = "overlay"
    VLAN = "vlan"

    def __str__(self) -> str:
        return str(self.value)
