from enum import Enum


class NetworkOutboundPath(str, Enum):
    NONE = "none"
    ROUTER = "router"
    UPSTREAM = "upstream"

    def __str__(self) -> str:
        return str(self.value)
