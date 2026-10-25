from enum import Enum


class StoragePathAddressing(str, Enum):
    DHCP = "dhcp"
    POOL = "pool"

    def __str__(self) -> str:
        return str(self.value)
