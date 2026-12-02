from enum import Enum


class IdentityProviderConfigRequestSecurity(str, Enum):
    LDAPS = "ldaps"
    PLAIN = "plain"
    STARTTLS = "starttls"

    def __str__(self) -> str:
        return str(self.value)
