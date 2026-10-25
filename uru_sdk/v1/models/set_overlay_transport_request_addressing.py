from enum import Enum


class SetOverlayTransportRequestAddressing(str, Enum):
    DHCP = "dhcp"
    POOL = "pool"

    def __str__(self) -> str:
        return str(self.value)
