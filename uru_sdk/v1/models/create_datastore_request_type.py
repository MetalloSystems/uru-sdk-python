from enum import Enum


class CreateDatastoreRequestType(str, Enum):
    DIR = "dir"
    LVMTHIN = "lvmthin"
    NFS = "nfs"
    RBD = "rbd"
    SAN = "san"

    def __str__(self) -> str:
        return str(self.value)
