from enum import Enum


class IfaceRecordModel(str, Enum):
    E1000 = "e1000"
    E1000E = "e1000e"
    PCNET = "pcnet"
    RTL8139 = "rtl8139"
    VIRTIO = "virtio"

    def __str__(self) -> str:
        return str(self.value)
