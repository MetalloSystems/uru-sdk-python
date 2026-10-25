from enum import Enum


class CreateBackupRequestMode(str, Enum):
    AUTO = "auto"
    FULL = "full"
    SYNTHETIC_FULL = "synthetic_full"

    def __str__(self) -> str:
        return str(self.value)
