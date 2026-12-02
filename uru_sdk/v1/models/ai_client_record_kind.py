from enum import Enum


class AIClientRecordKind(str, Enum):
    PERSON = "person"
    SERVICE_ACCOUNT = "service_account"

    def __str__(self) -> str:
        return str(self.value)
