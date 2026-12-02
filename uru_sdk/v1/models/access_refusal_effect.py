from enum import Enum


class AccessRefusalEffect(str, Enum):
    CHANGES = "changes"
    GAINS = "gains"
    LOSES = "loses"
    NARROWS = "narrows"
    WIDENS = "widens"

    def __str__(self) -> str:
        return str(self.value)
