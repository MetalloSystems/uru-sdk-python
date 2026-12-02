from enum import Enum


class ImageDefaultsFirmware(str, Enum):
    BIOS = "bios"
    UEFI = "uefi"
    VALUE_0 = ""

    def __str__(self) -> str:
        return str(self.value)
