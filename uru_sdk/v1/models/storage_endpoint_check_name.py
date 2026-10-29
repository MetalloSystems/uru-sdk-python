from enum import Enum


class StorageEndpointCheckName(str, Enum):
    BUCKET = "bucket"
    CREDENTIALS = "credentials"
    DELETE = "delete"
    READ = "read"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
