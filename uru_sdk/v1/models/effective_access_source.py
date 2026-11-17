from enum import Enum


class EffectiveAccessSource(str, Enum):
    FLEET_ADMIN = "fleet_admin"
    GROUP = "group"
    NONE = "none"
    OWN = "own"

    def __str__(self) -> str:
        return str(self.value)
