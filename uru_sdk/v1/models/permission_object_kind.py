from enum import Enum


class PermissionObjectKind(str, Enum):
    BACKUP = "backup"
    CLUSTER = "cluster"
    DATASTORE = "datastore"
    FLEET = "fleet"
    FOLDER = "folder"
    NETWORK = "network"
    NODE = "node"
    RESERVED_IP = "reserved_ip"
    ROUTER = "router"
    SECURITY_GROUP = "security_group"
    UPLINK = "uplink"
    VM = "vm"
    VPN_GATEWAY = "vpn_gateway"

    def __str__(self) -> str:
        return str(self.value)
