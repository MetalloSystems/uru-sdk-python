from enum import Enum


class GuestToolsSetupType0Phase(str, Enum):
    ACCEPTED = "accepted"
    DONE = "done"
    FAILED = "failed"
    GENERALIZING = "generalizing"
    OFFERED = "offered"
    PENDING = "pending"
    RUNNING_SCRIPT = "running_script"
    SPECIALIZING = "specializing"

    def __str__(self) -> str:
        return str(self.value)
