from enum import Enum


class GuestToolsUpdateType0Phase(str, Enum):
    DOWNLOADING = "downloading"
    FAILED = "failed"
    INSTALLING = "installing"
    OFFERED = "offered"
    ROLLED_BACK = "rolled_back"

    def __str__(self) -> str:
        return str(self.value)
