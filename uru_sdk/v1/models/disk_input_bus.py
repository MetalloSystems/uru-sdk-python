from enum import Enum


class DiskInputBus(str, Enum):
    IDE = "ide"
    SATA = "sata"
    SCSI = "scsi"
    VALUE_4 = ""
    VIRTIO = "virtio"

    def __str__(self) -> str:
        return str(self.value)
