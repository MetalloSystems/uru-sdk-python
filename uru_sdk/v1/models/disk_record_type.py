from enum import Enum


class DiskRecordType(str, Enum):
    BLOCK = "block"
    CDROM = "cdrom"
    FILE = "file"
    RBD = "rbd"
    VOLUME = "volume"

    def __str__(self) -> str:
        return str(self.value)
