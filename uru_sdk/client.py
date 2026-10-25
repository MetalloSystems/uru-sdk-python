"""Sign-in, task waiting and paging on top of the generated client."""

import time
import warnings
from collections.abc import Callable, Iterator
from types import TracebackType
from typing import Any, Self

import httpx

from . import _current
from .errors import TaskFailedError, UruError, error_for

# A token this close to its expiry is replaced before the call that would use it.
_EXPIRY_MARGIN = 60.0


class _TokenAuth(httpx.Auth):
    """Bearer auth that fetches its own token, and a new one when it expires or a call answers 401."""

    def __init__(self, fetch: Callable[[], tuple[str, float]]):
        self._fetch = fetch
        self._token = ""
        self._expires = float("-inf")

    def bearer(self, force: bool = False) -> str:
        if force or time.monotonic() >= self._expires - _EXPIRY_MARGIN:
            self._token, ttl = self._fetch()
            self._expires = time.monotonic() + ttl
        return f"Bearer {self._token}"

    def auth_flow(self, request: httpx.Request) -> Iterator[httpx.Request]:
        request.headers["Authorization"] = self.bearer()
        response = yield request
        if response.status_code == 401:
            request.headers["Authorization"] = self.bearer(force=True)
            yield request


def _task_id(task: Any) -> str:
    return task if isinstance(task, str) else getattr(task, "task_id", None) or task.id


def _ended(task: Any, task_id: str) -> bool:
    if task.status == "failed" or task.outcome == "error":
        raise TaskFailedError(task, task.message or f"task {task_id} failed")
    return task.status == "done"


class Uru:
    """A signed-in connection. Make one with connect()."""

    def __init__(self, client: _current.AuthenticatedClient, http: httpx.Client, token_http: httpx.Client):
        self.client = client
        self._http = http
        self._token_http = token_http

    def call(self, operation: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
        """Runs a generated operation (its sync_detailed) and returns the envelope's data.

        A failed response raises the UruError for its status.
        """
        # A generated operation warns about a deprecation from inside the SDK, which Python's default filters
        # hide. Its warnings are shown again from the caller's line, even if the operation then fails.
        # catch_warnings is not thread-safe.
        caught: list[warnings.WarningMessage] = []
        try:
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                response = operation(*args, client=self.client, **kwargs)
        finally:
            for warning in caught:
                warnings.warn(warning.message, warning.category, stacklevel=2)
        if response.status_code >= 400:
            raise error_for(int(response.status_code), response.content)
        return getattr(response.parsed, "data", response.parsed)

    def wait_task(self, task: Any, timeout: float = 600.0, interval: float = 1.0) -> Any:
        """Polls a task (its id, a task ref or a task) until it ends and returns it.

        A task that ends with outcome warning is a success. A failed one raises TaskFailedError, and one
        still running after timeout seconds raises TimeoutError.
        """
        task_id = _task_id(task)
        deadline = time.monotonic() + timeout
        while True:
            current = self.call(_current.get_task.sync_detailed, task_id)
            if _ended(current, task_id):
                return current
            if time.monotonic() >= deadline:
                raise TimeoutError(f"task {task_id} still running after {timeout}s")
            time.sleep(interval)

    def paginate(self, operation: Callable[..., Any], page_size: int = 100, **kwargs: Any) -> Iterator[Any]:
        """Yields every item of a list operation, asking for one page at a time.

        It takes only operations with both limit and offset: list_v_ms, list_nodes and list_datastores.
        It asks again from the end of what it got until a page is empty, so a server that returns fewer
        rows than page_size loses none. A server that ignores offset raises UruError.
        """
        offset = 0
        previous = None
        while True:
            page = self.call(operation, limit=page_size, offset=offset, **kwargs) or []
            if not page:
                return
            if page == previous:
                raise UruError("the list ignored offset and sent the same page twice")
            yield from page
            previous = page
            offset += len(page)

    def close(self) -> None:
        self._http.close()
        self._token_http.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        self.close()


def connect(
    url: str,
    client_id: str,
    client_secret: str,
    *,
    verify: bool = True,
    timeout: float = 30.0,
    transport: httpx.BaseTransport | None = None,
) -> Uru:
    """Signs in as a service account and returns the connection.

    url is the control plane's address, such as https://uru.example.com. Wrong credentials raise
    UnauthorizedError here. transport replaces the network, for tests.
    """
    url = url.rstrip("/")
    options: dict[str, Any] = {"timeout": timeout, "verify": verify}
    if transport:
        options["transport"] = transport
    token_http = httpx.Client(**options)

    def fetch() -> tuple[str, float]:
        response = token_http.post(
            f"{url}/oauth2/token", auth=(client_id, client_secret), data={"grant_type": "client_credentials"}
        )
        if response.status_code != 200:
            raise error_for(response.status_code, response.content)
        body = response.json()
        return body["access_token"], float(body.get("expires_in", 3600))

    auth = _TokenAuth(fetch)
    try:
        auth.bearer()
    except BaseException:
        token_http.close()
        raise
    http = httpx.Client(base_url=url + _current.API_PATH, auth=auth, **options)
    client = _current.AuthenticatedClient(base_url=url + _current.API_PATH, token="").set_httpx_client(http)
    return Uru(client, http, token_http)
