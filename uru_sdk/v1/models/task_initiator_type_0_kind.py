from enum import Enum


class TaskInitiatorType0Kind(str, Enum):
    SERVICE_ACCOUNT = "service_account"
    URU = "uru"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
