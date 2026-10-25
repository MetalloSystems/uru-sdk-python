from enum import Enum


class SupportEventType(str, Enum):
    DISABLED = "disabled"
    ENABLED = "enabled"
    GAP = "gap"
    GRANT_ENDED = "grant_ended"
    INVALID_DELIVERIES = "invalid_deliveries"
    REQUEST_ACCEPTED = "request_accepted"
    REQUEST_DECLINED = "request_declined"
    REQUEST_EXPIRED = "request_expired"
    REQUEST_RECEIVED = "request_received"
    REQUEST_REVOKED = "request_revoked"
    SESSION_ENDED = "session_ended"
    SESSION_STARTED = "session_started"

    def __str__(self) -> str:
        return str(self.value)
