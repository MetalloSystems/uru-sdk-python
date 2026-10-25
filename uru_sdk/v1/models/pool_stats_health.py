from enum import Enum


class PoolStatsHealth(str, Enum):
    DEGRADED = "degraded"
    FAILED = "failed"
    OK = "ok"
    RESYNCING = "resyncing"

    def __str__(self) -> str:
        return str(self.value)
