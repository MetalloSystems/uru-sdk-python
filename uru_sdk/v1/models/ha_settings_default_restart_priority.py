from enum import Enum


class HASettingsDefaultRestartPriority(str, Enum):
    DISABLED = "disabled"
    HIGH = "high"
    LOW = "low"
    MEDIUM = "medium"

    def __str__(self) -> str:
        return str(self.value)
