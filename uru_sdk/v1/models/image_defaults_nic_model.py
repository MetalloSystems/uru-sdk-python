from enum import Enum


class ImageDefaultsNicModel(str, Enum):
    E1000 = "e1000"
    E1000E = "e1000e"
    PCNET = "pcnet"
    RTL8139 = "rtl8139"
    VALUE_0 = ""
    VIRTIO = "virtio"

    def __str__(self) -> str:
        return str(self.value)
