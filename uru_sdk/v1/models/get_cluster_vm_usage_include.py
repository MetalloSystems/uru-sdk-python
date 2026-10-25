from enum import Enum


class GetClusterVMUsageInclude(str, Enum):
    ALL = "all"
    IDLE = "idle"
    OVERSIZED = "oversized"

    def __str__(self) -> str:
        return str(self.value)
