from enum import Enum


class BondMemberLacpState(str, Enum):
    CURRENT = "current"
    DEFAULTED = "defaulted"
    EXPIRED = "expired"

    def __str__(self) -> str:
        return str(self.value)
