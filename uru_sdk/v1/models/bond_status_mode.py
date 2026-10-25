from enum import Enum


class BondStatusMode(str, Enum):
    FAILOVER = "failover"
    LACP = "lacp"
    LOAD_BALANCE = "load_balance"
    VALUE_3 = ""

    def __str__(self) -> str:
        return str(self.value)
