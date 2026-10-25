from enum import Enum


class LicenseInfoStatus(str, Enum):
    EXPIRED = "expired"
    MISSING = "missing"
    REVOKED = "revoked"
    TAMPERED = "tampered"
    VALID = "valid"

    def __str__(self) -> str:
        return str(self.value)
