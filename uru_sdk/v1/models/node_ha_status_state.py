from enum import Enum


class NodeHAStatusState(str, Enum):
    FAILED = "failed"
    FAILING_OVER = "failing_over"
    FAILOVER_BLOCKED = "failover_blocked"
    OK = "ok"
    RECOVERING = "recovering"
    UNREACHABLE = "unreachable"

    def __str__(self) -> str:
        return str(self.value)
