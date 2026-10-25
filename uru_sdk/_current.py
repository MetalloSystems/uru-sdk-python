"""The one place that names the API major this layer is built on. A second
major gets its own copy of this module's imports, never an edit of the callers."""

from .v1 import AuthenticatedClient
from .v1.api.tasks import get_task

API_PATH = "/api/v1"

__all__ = ["API_PATH", "AuthenticatedClient", "get_task"]
