from enum import Enum


class ClusterUpdateStatus(str, Enum):
    CANCELED = "canceled"
    DONE = "done"
    PAUSED = "paused"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
