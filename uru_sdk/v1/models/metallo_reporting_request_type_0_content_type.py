from enum import Enum


class MetalloReportingRequestType0ContentType(str, Enum):
    APPLICATIONX_PROTOBUF = "application/x-protobuf"

    def __str__(self) -> str:
        return str(self.value)
