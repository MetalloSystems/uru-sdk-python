"""Errors the Uru SDK raises. Every one is a UruError."""

import json


class UruError(Exception):
    """An API call or a task failed. status is the HTTP status, None for a failed task."""

    def __init__(self, message: str, status: int | None = None, body: bytes = b""):
        super().__init__(message)
        self.message = message
        self.status = status
        self.body = body


class UnauthorizedError(UruError):
    """401: the token or the client credentials were refused."""


class UnlicensedError(UruError):
    """402: the license refuses the operation."""


class ForbiddenError(UruError):
    """403: the caller's roles do not allow it."""


class NotFoundError(UruError):
    """404"""


class ConflictError(UruError):
    """409: the resource is in a state that refuses the operation."""


class InvalidError(UruError):
    """422: the request failed validation."""


class LockedError(UruError):
    """423: the control plane is in lockdown."""


class TaskFailedError(UruError):
    """A task ended failed. task is the final task record."""

    def __init__(self, task: object, message: str):
        super().__init__(message)
        self.task = task


_BY_STATUS: dict[int, type[UruError]] = {
    401: UnauthorizedError,
    402: UnlicensedError,
    403: ForbiddenError,
    404: NotFoundError,
    409: ConflictError,
    422: InvalidError,
    423: LockedError,
}


def error_for(status: int, body: bytes) -> UruError:
    """The error for a failed response. 400 and 5xx are a plain UruError."""
    return _BY_STATUS.get(status, UruError)(_message(status, body), status, body)


def _message(status: int, body: bytes) -> str:
    try:
        message = json.loads(body).get("error")
    except (ValueError, AttributeError):
        message = None
    return message if isinstance(message, str) else f"HTTP {status}"
