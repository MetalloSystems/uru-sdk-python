from enum import Enum


class CPUBaselineVendor(str, Enum):
    AMD = "AMD"
    INTEL = "Intel"

    def __str__(self) -> str:
        return str(self.value)
