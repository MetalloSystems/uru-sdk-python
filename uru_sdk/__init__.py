"""Hand-written layer over the generated client in uru_sdk.v1."""

from . import errors
from .client import Uru, connect
from .errors import (
    ConflictError,
    ForbiddenError,
    InvalidError,
    LockedError,
    NotFoundError,
    TaskFailedError,
    UnauthorizedError,
    UnlicensedError,
    UruError,
)

__all__ = [
    "ConflictError",
    "ForbiddenError",
    "InvalidError",
    "LockedError",
    "NotFoundError",
    "TaskFailedError",
    "UnauthorizedError",
    "UnlicensedError",
    "Uru",
    "UruError",
    "connect",
    "errors",
]
