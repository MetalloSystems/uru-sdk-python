from enum import Enum


class CreateImageRequestFormat(str, Enum):
    ISO = "iso"
    OVA = "ova"
    QCOW2 = "qcow2"
    RAW = "raw"
    VALUE_0 = ""
    VHDX = "vhdx"
    VMDK = "vmdk"
    VPC = "vpc"

    def __str__(self) -> str:
        return str(self.value)
