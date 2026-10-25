from enum import Enum


class IdentityProviderInfoProviderType(str, Enum):
    ENTRA_ID = "entra_id"
    GENERIC_OIDC = "generic_oidc"
    GOOGLE_WORKSPACE = "google_workspace"
    KEYCLOAK = "keycloak"
    OKTA = "okta"

    def __str__(self) -> str:
        return str(self.value)
