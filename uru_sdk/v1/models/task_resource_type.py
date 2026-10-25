from enum import Enum


class TaskResourceType(str, Enum):
    CLUSTER = "cluster"
    DATASTORE = "datastore"
    NODE = "node"
    VALUE_4 = ""
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
