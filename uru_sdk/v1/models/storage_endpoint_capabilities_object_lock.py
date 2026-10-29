from enum import Enum


class StorageEndpointCapabilitiesObjectLock(str, Enum):
    DISABLED = "disabled"
    ENABLED = "enabled"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
