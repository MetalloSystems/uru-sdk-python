from enum import Enum


class VMUsageStatus(str, Enum):
    CREATING = "creating"
    ERROR = "error"
    MIGRATING = "migrating"
    RUNNING = "running"
    STOPPED = "stopped"
    SUSPENDED = "suspended"
    SUSPENDING = "suspending"

    def __str__(self) -> str:
        return str(self.value)
