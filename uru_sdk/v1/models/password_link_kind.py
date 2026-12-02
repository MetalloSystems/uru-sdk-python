from enum import Enum


class PasswordLinkKind(str, Enum):
    INVITE = "invite"
    RESET = "reset"

    def __str__(self) -> str:
        return str(self.value)
