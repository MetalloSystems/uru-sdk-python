from enum import Enum


class CreateVMRequestHaRestartPriority(str, Enum):
    CLUSTER_DEFAULT = "cluster_default"
    DISABLED = "disabled"
    HIGH = "high"
    LOW = "low"
    MEDIUM = "medium"

    def __str__(self) -> str:
        return str(self.value)
