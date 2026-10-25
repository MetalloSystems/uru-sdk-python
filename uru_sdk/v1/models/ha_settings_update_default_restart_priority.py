from enum import Enum


class HASettingsUpdateDefaultRestartPriority(str, Enum):
    DISABLED = "disabled"
    HIGH = "high"
    LOW = "low"
    MEDIUM = "medium"

    def __str__(self) -> str:
        return str(self.value)
