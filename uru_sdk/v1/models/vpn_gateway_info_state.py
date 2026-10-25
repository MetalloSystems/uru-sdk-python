from enum import Enum


class VPNGatewayInfoState(str, Enum):
    APPLYING = "applying"
    DEGRADED = "degraded"
    DELETING = "deleting"
    DEPLOYING = "deploying"
    DOWN = "down"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
