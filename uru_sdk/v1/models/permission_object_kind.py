from enum import Enum


class PermissionObjectKind(str, Enum):
    CLUSTER = "cluster"
    DATASTORE = "datastore"
    FLEET = "fleet"
    FOLDER = "folder"
    IMAGE = "image"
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
