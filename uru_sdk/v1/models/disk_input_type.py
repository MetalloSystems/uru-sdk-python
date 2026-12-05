from enum import Enum


class DiskInputType(str, Enum):
    CDROM = "cdrom"
    RBD = "rbd"
    VOLUME = "volume"

    def __str__(self) -> str:
        return str(self.value)
