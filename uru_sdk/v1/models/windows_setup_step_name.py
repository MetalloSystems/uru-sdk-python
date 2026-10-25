from enum import Enum


class WindowsSetupStepName(str, Enum):
    ADMINISTRATOR = "administrator"
    COMPUTER_NAME = "computer_name"
    DOMAIN = "domain"
    NETWORK = "network"

    def __str__(self) -> str:
        return str(self.value)
