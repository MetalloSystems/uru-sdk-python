from enum import Enum


class MfaPolicyBodyRequired(str, Enum):
    ALL = "all"
    FLEET_ADMINS = "fleet_admins"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
