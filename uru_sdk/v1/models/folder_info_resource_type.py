from enum import Enum


class FolderInfoResourceType(str, Enum):
    DATASTORE = "datastore"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
