import json
import runpy
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "quickstart.py"
TASK = {"id": "t1", "status": "done", "outcome": "ok"}


class FakeControl(BaseHTTPRequestHandler):
    """Just enough of a control plane for examples/quickstart.py: one VM, created and then deleted."""

    deleted = False

    def _answer(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _route(self):
        match (self.command, self.path.split("?")[0]):
            case ("POST", "/oauth2/token"):
                return 200, {"access_token": "tok", "token_type": "Bearer", "expires_in": 3600}
            case ("POST", "/api/v1/vms"):
                return 202, {"data": {"task_id": "t1", "vm_id": "vm1"}}
            case ("GET", "/api/v1/tasks/t1"):
                return 200, {"data": TASK}
            case ("GET", "/api/v1/vms/vm1"):
                if self.server.deleted:
                    return 404, {"error": "vm not found"}
                return 200, {"data": {"uuid": "vm1", "name": "quickstart", "status": "stopped"}}
            case ("DELETE", "/api/v1/vms/vm1"):
                self.server.deleted = True
                return 202, {"data": {"task_id": "t2", "vm_id": "vm1"}}
            case ("GET", "/api/v1/tasks/t2"):
                return 200, {"data": {**TASK, "id": "t2"}}
        return 404, {"error": f"no route {self.command} {self.path}"}

    def do_GET(self):
        self._answer(*self._route())

    do_POST = do_DELETE = do_GET

    def log_message(self, *args):
        pass


@pytest.fixture
def control_url():
    server = ThreadingHTTPServer(("127.0.0.1", 0), FakeControl)
    server.deleted = False
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    server.server_close()


def test_the_quickstart_creates_reads_and_deletes_a_vm(control_url, monkeypatch, capsys):
    monkeypatch.setenv("URU_URL", control_url)
    monkeypatch.setenv("URU_CLIENT_ID", "sa-id")
    monkeypatch.setenv("URU_CLIENT_SECRET", "sa-secret")
    runpy.run_path(str(EXAMPLE), run_name="__main__")
    assert capsys.readouterr().out == "quickstart stopped\nquickstart deleted\n"


def test_the_quickstart_fails_when_the_vm_is_still_there(control_url, monkeypatch):
    monkeypatch.setenv("URU_URL", control_url)
    monkeypatch.setenv("URU_CLIENT_ID", "sa-id")
    monkeypatch.setenv("URU_CLIENT_SECRET", "sa-secret")
    monkeypatch.setattr(FakeControl, "do_DELETE", lambda self: self._answer(202, {"data": {"task_id": "t2", "vm_id": "vm1"}}))
    with pytest.raises(SystemExit, match="still there"):
        runpy.run_path(str(EXAMPLE), run_name="__main__")
