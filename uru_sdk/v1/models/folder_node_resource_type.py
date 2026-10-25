from enum import Enum


class FolderNodeResourceType(str, Enum):
    DATASTORE = "datastore"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
