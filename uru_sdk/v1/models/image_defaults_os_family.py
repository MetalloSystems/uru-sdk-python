from enum import Enum


class ImageDefaultsOsFamily(str, Enum):
    LINUX = "linux"
    OTHER = "other"
    VALUE_0 = ""
    WINDOWS = "windows"

    def __str__(self) -> str:
        return str(self.value)
