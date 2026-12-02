from enum import Enum


class PasswordLinkStateStatus(str, Enum):
    EXPIRED = "expired"
    NONE = "none"
    OPEN = "open"

    def __str__(self) -> str:
        return str(self.value)
