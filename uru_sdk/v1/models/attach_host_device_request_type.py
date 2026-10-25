from enum import Enum


class AttachHostDeviceRequestType(str, Enum):
    PCI = "pci"
    USB = "usb"

    def __str__(self) -> str:
        return str(self.value)
