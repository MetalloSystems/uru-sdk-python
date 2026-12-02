from enum import Enum


class CreateFolderRequestResourceType(str, Enum):
    DATASTORE = "datastore"
    IMAGE = "image"
    NETWORK = "network"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
