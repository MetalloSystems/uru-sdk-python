from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.migrate_vm_request import MigrateVMRequest
from ...models.task_ref_envelope import TaskRefEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: MigrateVMRequest,
    include_system: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["include_system"] = include_system

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/vms/{id}/migrate".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | TaskRefEnvelope | None:
    if response.status_code == 202:
        response_202 = TaskRefEnvelope.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 413:
        response_413 = ErrorResponse.from_dict(response.json())

        return response_413

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | TaskRefEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: MigrateVMRequest,
    include_system: bool | Unset = UNSET,
) -> Response[ErrorResponse | TaskRefEnvelope]:
    r"""Migrate VM

     A running VM is live-migrated; a stopped VM is cold-migrated (the definition moves, no memory
    transfer). The mode follows the VM's status; any other status is rejected with 409. All disks and
    CD-ROM ISOs must be on shared storage (NFS, Ceph or SAN). A running VM with network_pending_restart
    set is refused with 409 \"it has a pending network change, so restart it first\".

    Args:
        id (UUID):
        include_system (bool | Unset):
        body (MigrateVMRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TaskRefEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        include_system=include_system,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: MigrateVMRequest,
    include_system: bool | Unset = UNSET,
) -> ErrorResponse | TaskRefEnvelope | None:
    r"""Migrate VM

     A running VM is live-migrated; a stopped VM is cold-migrated (the definition moves, no memory
    transfer). The mode follows the VM's status; any other status is rejected with 409. All disks and
    CD-ROM ISOs must be on shared storage (NFS, Ceph or SAN). A running VM with network_pending_restart
    set is refused with 409 \"it has a pending network change, so restart it first\".

    Args:
        id (UUID):
        include_system (bool | Unset):
        body (MigrateVMRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TaskRefEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        include_system=include_system,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: MigrateVMRequest,
    include_system: bool | Unset = UNSET,
) -> Response[ErrorResponse | TaskRefEnvelope]:
    r"""Migrate VM

     A running VM is live-migrated; a stopped VM is cold-migrated (the definition moves, no memory
    transfer). The mode follows the VM's status; any other status is rejected with 409. All disks and
    CD-ROM ISOs must be on shared storage (NFS, Ceph or SAN). A running VM with network_pending_restart
    set is refused with 409 \"it has a pending network change, so restart it first\".

    Args:
        id (UUID):
        include_system (bool | Unset):
        body (MigrateVMRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TaskRefEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        include_system=include_system,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: MigrateVMRequest,
    include_system: bool | Unset = UNSET,
) -> ErrorResponse | TaskRefEnvelope | None:
    r"""Migrate VM

     A running VM is live-migrated; a stopped VM is cold-migrated (the definition moves, no memory
    transfer). The mode follows the VM's status; any other status is rejected with 409. All disks and
    CD-ROM ISOs must be on shared storage (NFS, Ceph or SAN). A running VM with network_pending_restart
    set is refused with 409 \"it has a pending network change, so restart it first\".

    Args:
        id (UUID):
        include_system (bool | Unset):
        body (MigrateVMRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TaskRefEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            include_system=include_system,
        )
    ).parsed
