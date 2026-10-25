from enum import Enum


class VMRecordHaGuestMonitoring(str, Enum):
    CLUSTER_DEFAULT = "cluster_default"
    DISABLED = "disabled"
    ENABLED = "enabled"

    def __str__(self) -> str:
        return str(self.value)
