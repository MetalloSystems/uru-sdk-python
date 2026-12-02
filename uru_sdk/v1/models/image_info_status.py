from enum import Enum


class ImageInfoStatus(str, Enum):
    DELETING = "deleting"
    FAILED = "failed"
    IMPORTING = "importing"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
