from enum import Enum


class RoleBuiltin(str, Enum):
    FLEET_ADMIN = "fleet_admin"
    FLEET_READ_ONLY = "fleet_read_only"
    VALUE_2 = ""

    def __str__(self) -> str:
        return str(self.value)
