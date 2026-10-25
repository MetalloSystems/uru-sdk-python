from enum import Enum


class UpdateUplinkRequestTeamingMode(str, Enum):
    FAILOVER = "failover"
    LACP = "lacp"
    LOAD_BALANCE = "load_balance"

    def __str__(self) -> str:
        return str(self.value)
