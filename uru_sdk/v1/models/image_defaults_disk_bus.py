from enum import Enum


class ImageDefaultsDiskBus(str, Enum):
    IDE = "ide"
    SATA = "sata"
    SCSI = "scsi"
    VALUE_0 = ""
    VIRTIO = "virtio"

    def __str__(self) -> str:
        return str(self.value)
