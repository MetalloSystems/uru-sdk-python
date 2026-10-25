from enum import Enum


class UplinkInfoRole(str, Enum):
    BOTH = "both"
    OVERLAY = "overlay"
    VALUE_3 = ""
    VLAN = "vlan"

    def __str__(self) -> str:
        return str(self.value)
