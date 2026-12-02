from enum import Enum


class GetClusterVMUsageInclude(str, Enum):
    ALL = "all"
    AT_CPU_LIMIT = "at_cpu_limit"
    IDLE = "idle"
    OVERSIZED = "oversized"

    def __str__(self) -> str:
        return str(self.value)
