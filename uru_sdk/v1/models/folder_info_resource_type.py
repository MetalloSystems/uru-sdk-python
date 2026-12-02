from enum import Enum


class FolderInfoResourceType(str, Enum):
    DATASTORE = "datastore"
    IMAGE = "image"
    NETWORK = "network"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
