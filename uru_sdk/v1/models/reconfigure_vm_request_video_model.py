from enum import Enum


class ReconfigureVMRequestVideoModel(str, Enum):
    CIRRUS = "cirrus"
    VGA = "vga"
    VIRTIO = "virtio"

    def __str__(self) -> str:
        return str(self.value)
