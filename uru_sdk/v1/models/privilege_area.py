from enum import Enum


class PrivilegeArea(str, Enum):
    CLUSTER = "cluster"
    COMMON = "common"
    DATASTORE = "datastore"
    FLEET = "fleet"
    FOLDER = "folder"
    IMAGE = "image"
    NETWORK = "network"
    NODE = "node"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
