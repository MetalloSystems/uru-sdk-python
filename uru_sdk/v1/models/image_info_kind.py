from enum import Enum


class ImageInfoKind(str, Enum):
    DISK = "disk"
    ISO = "iso"

    def __str__(self) -> str:
        return str(self.value)
