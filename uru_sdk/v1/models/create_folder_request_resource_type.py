from enum import Enum


class CreateFolderRequestResourceType(str, Enum):
    DATASTORE = "datastore"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
