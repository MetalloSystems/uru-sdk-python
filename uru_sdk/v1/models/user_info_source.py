from enum import Enum


class UserInfoSource(str, Enum):
    IDP = "idp"
    LOCAL = "local"

    def __str__(self) -> str:
        return str(self.value)
