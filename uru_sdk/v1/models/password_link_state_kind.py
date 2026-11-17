from enum import Enum


class PasswordLinkStateKind(str, Enum):
    INVITE = "invite"
    RESET = "reset"

    def __str__(self) -> str:
        return str(self.value)
