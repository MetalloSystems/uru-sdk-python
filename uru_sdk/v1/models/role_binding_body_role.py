from enum import Enum


class RoleBindingBodyRole(str, Enum):
    CLUSTER_ADMIN = "cluster_admin"
    FLEET_ADMIN = "fleet_admin"
    OPERATOR = "operator"
    VIEWER = "viewer"

    def __str__(self) -> str:
        return str(self.value)
