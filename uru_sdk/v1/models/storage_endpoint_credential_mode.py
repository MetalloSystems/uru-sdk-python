from enum import Enum


class StorageEndpointCredentialMode(str, Enum):
    ASSUME_ROLE = "assume_role"
    STATIC = "static"
    WEB_IDENTITY = "web_identity"

    def __str__(self) -> str:
        return str(self.value)
