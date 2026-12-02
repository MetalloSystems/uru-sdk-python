from enum import Enum


class TaskInitiatorType0Reason(str, Enum):
    AUTOSTART = "autostart"
    BALANCER = "balancer"
    CLUSTER_UPDATE = "cluster_update"
    EVACUATION = "evacuation"
    HA_FAILOVER = "ha_failover"
    HA_GUEST_MONITORING = "ha_guest_monitoring"
    PROVISIONING = "provisioning"
    VALUE_8 = ""
    VPN = "vpn"

    def __str__(self) -> str:
        return str(self.value)
