import json
import warnings
from types import SimpleNamespace

import httpx
import pytest

import uru_sdk
from uru_sdk import errors
from uru_sdk.v1.api.tasks import get_task
from uru_sdk.v1.api.vms import create_vm, list_v_ms
from uru_sdk.v1.models.create_vm_request import CreateVMRequest

BASE = "https://uru.test"
TASK_ID = "0198a3b0-0000-7000-8000-000000000001"


class Server:
    """A stand-in control plane: counts token requests and answers routes."""

    def __init__(self):
        self.tokens = 0
        self.expires_in = 3600
        self.reject_token = False
        self.routes = {}
        self.seen = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        if request.url.path == "/oauth2/token":
            self.tokens += 1
            if self.reject_token:
                return httpx.Response(401, json={"error": "invalid_client"})
            return httpx.Response(
                200,
                json={"access_token": f"tok{self.tokens}", "token_type": "Bearer", "expires_in": self.expires_in},
            )
        answer = self.routes[(request.method, request.url.path)]
        return answer(request) if callable(answer) else answer

    def connect(self, **kw):
        return uru_sdk.connect(BASE, "sa-id", "sa-secret", transport=httpx.MockTransport(self), **kw)


def envelope(data, status=200):
    return httpx.Response(status, json={"data": data})


def task_response(status, outcome=None, message=None):
    data = {"id": TASK_ID, "status": status}
    if outcome:
        data["outcome"] = outcome
    if message:
        data["message"] = message
    return envelope(data)


def test_connect_sends_the_credentials_to_the_token_endpoint_with_basic_auth():
    server = Server()
    server.connect()
    request = server.seen[0]
    assert request.method == "POST"
    assert str(request.url) == f"{BASE}/oauth2/token"
    assert request.headers["authorization"] == "Basic c2EtaWQ6c2Etc2VjcmV0"
    assert request.content == b"grant_type=client_credentials"
    assert request.headers["content-type"] == "application/x-www-form-urlencoded"


def test_connect_with_wrong_credentials_raises_unauthorized_with_the_servers_message():
    server = Server()
    server.reject_token = True
    with pytest.raises(errors.UnauthorizedError) as caught:
        server.connect()
    assert caught.value.message == "invalid_client"


def test_a_trailing_slash_on_the_url_is_harmless():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = envelope([])
    with uru_sdk.connect(BASE + "/", "a", "b", transport=httpx.MockTransport(server)) as uru:
        uru.call(list_v_ms.sync_detailed)
    assert str(server.seen[-1].url) == f"{BASE}/api/v1/vms"


def test_calls_carry_the_bearer_token_under_api_v1():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = envelope([])
    uru = server.connect()
    uru.call(list_v_ms.sync_detailed)
    request = server.seen[-1]
    assert str(request.url) == f"{BASE}/api/v1/vms"
    assert request.headers["authorization"] == "Bearer tok1"


def test_call_unwraps_the_envelope():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = envelope([{"uuid": "a", "name": "web"}])
    vms = server.connect().call(list_v_ms.sync_detailed)
    assert [vm.name for vm in vms] == ["web"]


def test_call_returns_the_task_ref_of_a_202():
    server = Server()
    server.routes[("POST", "/api/v1/vms")] = envelope({"task_id": TASK_ID, "vm_id": "vm1"}, 202)
    ref = server.connect().call(create_vm.sync_detailed, body=CreateVMRequest(name="web", vcpus=1, memory_mb=512))
    assert ref.task_id == TASK_ID
    assert ref.vm_id == "vm1"


@pytest.mark.parametrize(
    ("status", "cls"),
    [(404, errors.NotFoundError), (409, errors.ConflictError), (422, errors.InvalidError), (500, errors.UruError)],
)
def test_call_raises_the_typed_error_of_a_failed_response(status, cls):
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = httpx.Response(status, json={"error": "boom"})
    with pytest.raises(cls) as caught:
        server.connect().call(list_v_ms.sync_detailed)
    assert type(caught.value) is cls
    assert caught.value.message == "boom"
    assert caught.value.status == status


def test_call_raises_for_a_status_the_spec_does_not_document():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = httpx.Response(503, text="down")
    with pytest.raises(errors.UruError) as caught:
        server.connect().call(list_v_ms.sync_detailed)
    assert caught.value.status == 503
    assert caught.value.body == b"down"


def test_a_401_fetches_a_new_token_and_retries_once():
    server = Server()
    answers = iter([httpx.Response(401, json={"error": "expired"}), envelope([])])
    server.routes[("GET", "/api/v1/vms")] = lambda request: next(answers)
    uru = server.connect()
    assert uru.call(list_v_ms.sync_detailed) == []
    assert server.tokens == 2
    assert server.seen[-1].headers["authorization"] == "Bearer tok2"


def test_a_second_401_is_raised_not_retried_again():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = httpx.Response(401, json={"error": "expired"})
    with pytest.raises(errors.UnauthorizedError):
        server.connect().call(list_v_ms.sync_detailed)
    assert server.tokens == 2


def test_a_token_about_to_expire_is_replaced_before_the_call():
    server = Server()
    server.expires_in = 30
    server.routes[("GET", "/api/v1/vms")] = envelope([])
    uru = server.connect()
    uru.call(list_v_ms.sync_detailed)
    assert server.tokens == 2
    assert server.seen[-1].headers["authorization"] == "Bearer tok2"


def test_a_fresh_token_is_reused():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = envelope([])
    uru = server.connect()
    uru.call(list_v_ms.sync_detailed)
    uru.call(list_v_ms.sync_detailed)
    assert server.tokens == 1


def test_wait_task_polls_until_done_and_returns_the_task():
    server = Server()
    answers = iter([task_response("running"), task_response("running"), task_response("done", "ok")])
    server.routes[("GET", f"/api/v1/tasks/{TASK_ID}")] = lambda request: next(answers)
    task = server.connect().wait_task(TASK_ID, interval=0)
    assert task.status == "done"
    assert task.outcome == "ok"
    assert sum(r.url.path.startswith("/api/v1/tasks") for r in server.seen) == 3


def test_wait_task_accepts_a_task_ref():
    server = Server()
    server.routes[("GET", f"/api/v1/tasks/{TASK_ID}")] = task_response("done", "ok")
    uru = server.connect()
    server.routes[("POST", "/api/v1/vms")] = envelope({"task_id": TASK_ID, "vm_id": "vm1"}, 202)
    ref = uru.call(create_vm.sync_detailed, body=CreateVMRequest(name="web", vcpus=1, memory_mb=512))
    assert uru.wait_task(ref).id == TASK_ID


def test_wait_task_treats_a_warning_as_success():
    server = Server()
    server.routes[("GET", f"/api/v1/tasks/{TASK_ID}")] = task_response("done", "warning", "pending reboot")
    assert server.connect().wait_task(TASK_ID, interval=0).outcome == "warning"


def test_wait_task_raises_task_failed_with_the_task_message():
    server = Server()
    server.routes[("GET", f"/api/v1/tasks/{TASK_ID}")] = task_response("failed", "error", "no capacity")
    with pytest.raises(errors.TaskFailedError) as caught:
        server.connect().wait_task(TASK_ID, interval=0)
    assert str(caught.value) == "no capacity"
    assert caught.value.task.id == TASK_ID


def test_wait_task_without_a_message_still_says_which_task_failed():
    server = Server()
    server.routes[("GET", f"/api/v1/tasks/{TASK_ID}")] = task_response("failed")
    with pytest.raises(errors.TaskFailedError) as caught:
        server.connect().wait_task(TASK_ID, interval=0)
    assert TASK_ID in str(caught.value)


def test_wait_task_raises_timeout_when_it_keeps_running():
    server = Server()
    polls = []

    def running(request):
        polls.append(request)
        assert len(polls) < 100, "wait_task kept polling past its timeout"
        return task_response("running")

    server.routes[("GET", f"/api/v1/tasks/{TASK_ID}")] = running
    with pytest.raises(TimeoutError) as caught:
        server.connect().wait_task(TASK_ID, timeout=0.05, interval=0.01)
    assert TASK_ID in str(caught.value)


def test_wait_task_raises_a_failed_poll():
    server = Server()
    server.routes[("GET", f"/api/v1/tasks/{TASK_ID}")] = httpx.Response(404, json={"error": "no such task"})
    with pytest.raises(errors.NotFoundError):
        server.connect().wait_task(TASK_ID, interval=0)


def _pages_of(count, clamp=None):
    items = [{"uuid": str(i), "name": f"vm{i}"} for i in range(count)]

    def page(request):
        q = request.url.params
        limit = int(q["limit"]) if clamp is None else min(int(q["limit"]), clamp)
        offset = int(q.get("offset", 0))
        return envelope(items[offset : offset + limit])

    return page


def _offsets(server):
    return [int(r.url.params["offset"]) for r in server.seen if r.url.path == "/api/v1/vms"]


def test_paginate_walks_every_page_and_stops_on_an_empty_one():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = _pages_of(5)
    names = [vm.name for vm in server.connect().paginate(list_v_ms.sync_detailed, page_size=2)]
    assert names == [f"vm{i}" for i in range(5)]
    assert _offsets(server) == [0, 2, 4, 5]


def test_paginate_asks_again_after_an_exactly_full_last_page():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = _pages_of(4)
    assert len(list(server.connect().paginate(list_v_ms.sync_detailed, page_size=2))) == 4
    assert _offsets(server) == [0, 2, 4]


def test_paginate_loses_nothing_when_the_server_clamps_the_page_size():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = _pages_of(5, clamp=2)
    names = [vm.name for vm in server.connect().paginate(list_v_ms.sync_detailed, page_size=100)]
    assert names == [f"vm{i}" for i in range(5)]
    assert _offsets(server) == [0, 2, 4, 5]


def test_paginate_gives_up_on_a_server_that_ignores_offset():
    server = Server()
    first_page = [{"uuid": "a", "name": "x"}, {"uuid": "b", "name": "y"}]
    asked = []

    def ignoring_offset(request):
        asked.append(request)
        assert len(asked) < 50, "paginate kept asking a server that ignores offset"
        return envelope(first_page)

    server.routes[("GET", "/api/v1/vms")] = ignoring_offset
    pages = server.connect().paginate(list_v_ms.sync_detailed, page_size=2)
    with pytest.raises(errors.UruError, match="ignored offset"):
        list(pages)
    assert len(_offsets(server)) == 2


def test_paginate_passes_other_arguments_through():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = envelope([])
    list(server.connect().paginate(list_v_ms.sync_detailed, include_system=True))
    assert server.seen[-1].url.params["include_system"] == "true"


def test_paginate_is_lazy():
    server = Server()
    server.routes[("GET", "/api/v1/vms")] = envelope([{"uuid": "a", "name": "x"}] * 3)
    pages = server.connect().paginate(list_v_ms.sync_detailed, page_size=3)
    assert not any(r.url.path == "/api/v1/vms" for r in server.seen)
    next(pages)
    assert sum(r.url.path == "/api/v1/vms" for r in server.seen) == 1


def test_tls_is_verified_unless_told_otherwise(monkeypatch):
    seen = []
    real = httpx.Client

    def spy(**kwargs):
        seen.append(kwargs)
        return real(**kwargs)

    monkeypatch.setattr("uru_sdk.client.httpx.Client", spy)
    server = Server()
    server.connect()
    assert [kw["verify"] for kw in seen] == [True, True]
    seen.clear()
    server.connect(verify=False)
    assert [kw["verify"] for kw in seen] == [False, False]


def test_the_context_manager_closes_the_connection():
    server = Server()
    with server.connect() as uru:
        http = uru.client.get_httpx_client()
    assert http.is_closed


def test_the_generated_client_is_exposed_for_calls_the_layer_does_not_wrap():
    server = Server()
    server.routes[("GET", f"/api/v1/tasks/{TASK_ID}")] = task_response("done", "ok")
    uru = server.connect()
    response = get_task.sync_detailed(TASK_ID, client=uru.client)
    assert response.parsed.data.status == "done"
    assert json.loads(response.content)["data"]["id"] == TASK_ID


def _kwargs_that_warn():
    warnings.warn("GET /vms is deprecated and will be removed from the API", DeprecationWarning, stacklevel=3)


def _operation_that_warns(*, client):
    # The shape of a generated operation: its _get_kwargs warns one frame down from it.
    _kwargs_that_warn()
    return SimpleNamespace(status_code=200, content=b"", parsed=SimpleNamespace(data="ok"))


def test_call_shows_a_deprecation_warning_of_the_operation_at_the_callers_line():
    uru = Server().connect()
    with pytest.warns(DeprecationWarning, match="GET /vms is deprecated") as record:
        assert uru.call(_operation_that_warns) == "ok"
    assert [w.filename for w in record] == [__file__]


def test_call_without_a_warning_emits_none():
    uru = Server().connect()
    quiet = lambda *, client: SimpleNamespace(status_code=200, content=b"", parsed=SimpleNamespace(data=1))  # noqa: E731
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert uru.call(quiet) == 1


def test_call_shows_the_deprecation_warning_even_when_the_operation_fails():
    uru = Server().connect()

    def fails(*, client):
        _kwargs_that_warn()
        raise httpx.ConnectError("refused")

    with pytest.warns(DeprecationWarning, match="GET /vms is deprecated"), pytest.raises(httpx.ConnectError):
        uru.call(fails)
