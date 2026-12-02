from enum import Enum


class CreateIdentityProviderRequestProviderType(str, Enum):
    ACTIVE_DIRECTORY = "active_directory"
    ENTRA_ID = "entra_id"
    GENERIC_OIDC = "generic_oidc"
    GOOGLE_WORKSPACE = "google_workspace"
    KEYCLOAK = "keycloak"
    LDAP = "ldap"
    OKTA = "okta"

    def __str__(self) -> str:
        return str(self.value)
