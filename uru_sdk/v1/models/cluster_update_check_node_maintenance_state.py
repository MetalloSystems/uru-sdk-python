from enum import Enum


class ClusterUpdateCheckNodeMaintenanceState(str, Enum):
    EVACUATE_FAILED = "evacuate_failed"
    EVACUATING = "evacuating"
    INSTALLING = "installing"
    INSTALL_FAILED = "install_failed"
    IN_MAINTENANCE = "in_maintenance"
    NONE = "none"
    REBOOTING = "rebooting"
    UPDATE_REVERTED = "update_reverted"
    UPDATE_STAGED = "update_staged"

    def __str__(self) -> str:
        return str(self.value)
