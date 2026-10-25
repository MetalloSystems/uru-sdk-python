from enum import Enum


class DatastoreNodeState(str, Enum):
    LOST = "lost"
    MOUNTED = "mounted"
    NO_LUN = "no_lun"
    OFFLINE = "offline"
    UNMOUNTED = "unmounted"
    UNREPORTED = "unreported"

    def __str__(self) -> str:
        return str(self.value)
