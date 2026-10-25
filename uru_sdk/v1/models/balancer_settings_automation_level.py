from enum import Enum


class BalancerSettingsAutomationLevel(str, Enum):
    FULLY_AUTOMATED = "fully_automated"
    MANUAL = "manual"
    PARTIALLY_AUTOMATED = "partially_automated"

    def __str__(self) -> str:
        return str(self.value)
