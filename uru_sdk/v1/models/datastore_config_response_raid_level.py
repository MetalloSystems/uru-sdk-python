from enum import Enum


class DatastoreConfigResponseRaidLevel(str, Enum):
    NONE = "none"
    RAID1 = "raid1"
    RAID10 = "raid10"
    RAID5 = "raid5"
    RAID6 = "raid6"

    def __str__(self) -> str:
        return str(self.value)
