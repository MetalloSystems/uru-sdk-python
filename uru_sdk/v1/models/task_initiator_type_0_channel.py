from enum import Enum


class TaskInitiatorType0Channel(str, Enum):
    API = "api"
    MCP = "mcp"
    UI = "ui"
    VALUE_3 = ""

    def __str__(self) -> str:
        return str(self.value)
