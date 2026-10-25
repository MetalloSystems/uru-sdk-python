from enum import Enum


class GuestToolsStatus(str, Enum):
    NOT_INSTALLED = "not_installed"
    NOT_RESPONDING = "not_responding"
    NOT_RUNNING = "not_running"
    RESTART_REQUIRED = "restart_required"
    RUNNING = "running"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
