# Uru Python SDK

[![CI](https://github.com/MetalloSystems/uru-sdk-python/actions/workflows/ci.yml/badge.svg)](https://github.com/MetalloSystems/uru-sdk-python/actions/workflows/ci.yml)

Client for the Uru HTTP API: a client generated from its OpenAPI specification, and a small hand-written layer on top of it.

- Each release is built from one Uru release and talks to that release line and its patch releases. Its CHANGELOG entry names the line.
- API versions: `v1` (`/api/v1`). Each API major version has its own namespace, so a later one is added beside it.

## Install

```sh
pip install "git+https://github.com/MetalloSystems/uru-sdk-python@vX.Y.Z"
```

Replace `X.Y.Z` with a version from this repository's tags. The repository is private, so pip needs access to it: an SSH key (`git+ssh://git@github.com/MetalloSystems/uru-sdk-python@vX.Y.Z`) or a token in the URL.

The generated API client lives in the `uru_sdk.v1` package.

## Usage

Create a service account in the web UI (Administration, Fleet, Service Accounts) and give it a role. Save its client ID and secret: the secret is shown once.

`uru_sdk.connect` signs in with the client credentials grant and keeps the token fresh: it fetches a new one before it expires and once after a 401. This example is `examples/quickstart.py`. It creates a VM, waits for the task, reads the VM and deletes it.

```python
import os

import uru_sdk
from uru_sdk.errors import NotFoundError
from uru_sdk.v1.api.vms import create_vm, delete_vm, get_vm
from uru_sdk.v1.models.create_vm_request import CreateVMRequest

with uru_sdk.connect(os.environ["URU_URL"], os.environ["URU_CLIENT_ID"], os.environ["URU_CLIENT_SECRET"]) as uru:
    ref = uru.call(create_vm.sync_detailed, body=CreateVMRequest(name="quickstart", vcpus=1, memory_mb=512))
    uru.wait_task(ref)

    vm = uru.call(get_vm.sync_detailed, ref.vm_id)
    print(vm.name, vm.status)

    uru.wait_task(uru.call(delete_vm.sync_detailed, ref.vm_id, delete_disks=True))

    try:
        uru.call(get_vm.sync_detailed, ref.vm_id)
        raise SystemExit("the VM is still there")
    except NotFoundError:
        print("quickstart deleted")
```

The layer in `uru_sdk`:

- `connect(url, client_id, client_secret)` returns a connection. Use it as a context manager.
- `uru.call(operation, ...)` runs a generated operation (the `sync_detailed` function of any module in `uru_sdk.v1.api`) and returns the response's data. A failed response raises an error.
- `uru.wait_task(task, timeout=600, interval=1)` waits for a task (its id, a task reference or a task) and returns it. A task that ends with outcome `warning` is a success.
- `uru.paginate(operation, page_size=100, ...)` yields every item of `list_v_ms`, `list_nodes` or `list_datastores`, the list operations that take both `limit` and `offset`. It asks again until a page is empty, so a server that clamps the page size loses nothing.
- `uru.client` is the generated `AuthenticatedClient`, for the generated functions' own use.

Every error is a `uru_sdk.errors.UruError` with `status`, `message` and `body`. `UnauthorizedError` (401), `UnlicensedError` (402), `ForbiddenError` (403), `NotFoundError` (404), `ConflictError` (409), `InvalidError` (422) and `LockedError` (423) say what went wrong. Other failures, 400 and 5xx, are a plain `UruError`. `TaskFailedError` has the failed task in `task`. A task still running after its timeout raises the built-in `TimeoutError`.

## Supported Uru versions

Each release states in its CHANGELOG entry the Uru versions it supports. Until Uru 2 that is the release line the SDK was built from (for example Uru 0.6.x). From Uru 2 on it is the two newest Uru majors, N and N-1. An SDK release follows every Uru release, patches of a supported line included.

An endpoint or field that Uru deprecates is flagged in this SDK: its docstring says "Deprecated.", calling a deprecated endpoint emits a `DeprecationWarning`, and the CHANGELOG entry lists it under Deprecations. It stays for at least one more release before it is removed. The CHANGELOG entry of each release lists what changed in the API since the previous one, so reading the entries between two versions shows what changed between them.

## Generated, not edited

`uru_sdk/v1/` is generated from `spec/openapi.json` by `scripts/generate.sh` and is never edited by hand. Everything else here is hand-written. Uru pushes a new spec on each of its releases, and this repository then regenerates, tests, commits and tags its own code. See CONTRIBUTING.md.

Released under the MIT license.
