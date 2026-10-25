from enum import Enum


class DiskInputFormat(str, Enum):
    QCOW2 = "qcow2"
    RAW = "raw"
    VALUE_2 = ""

    def __str__(self) -> str:
        return str(self.value)
