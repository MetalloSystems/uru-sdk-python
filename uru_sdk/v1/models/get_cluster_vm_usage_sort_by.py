from enum import Enum


class GetClusterVMUsageSortBy(str, Enum):
    CPU = "cpu"
    DISK_ALLOCATED = "disk_allocated"
    DISK_IO = "disk_io"
    MEMORY = "memory"
    NETWORK = "network"

    def __str__(self) -> str:
        return str(self.value)
