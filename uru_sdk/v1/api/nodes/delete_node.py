from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.envelope import Envelope
from ...models.error_response import ErrorResponse
from ...models.task_ref_envelope import TaskRefEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    force: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["force"] = force

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/nodes/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Envelope | ErrorResponse | TaskRefEnvelope | None:
    if response.status_code == 200:
        response_200 = Envelope.from_dict(response.json())

        return response_200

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

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Envelope | ErrorResponse | TaskRefEnvelope]:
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
    force: bool | Unset = UNSET,
) -> Response[Envelope | ErrorResponse | TaskRefEnvelope]:
    """Remove node

     Removes a node from the cluster. A user VM still blocks removal and is named in the 409; a system VM
    is migrated off the node automatically instead, and the response is 202 with a task tracking that.

    force=true additionally drops the VM records of an **offline** node, for a host that is never coming
    back. This is destructive and cannot be undone: the host is never contacted, so any guest still
    running on it keeps running with nothing managing it and must be destroyed by hand, and the IP and
    MAC its VMs held are released for reassignment to other VMs. An online node is refused with 409
    whatever force says.

    Args:
        id (UUID):
        force (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Envelope | ErrorResponse | TaskRefEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        force=force,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = UNSET,
) -> Envelope | ErrorResponse | TaskRefEnvelope | None:
    """Remove node

     Removes a node from the cluster. A user VM still blocks removal and is named in the 409; a system VM
    is migrated off the node automatically instead, and the response is 202 with a task tracking that.

    force=true additionally drops the VM records of an **offline** node, for a host that is never coming
    back. This is destructive and cannot be undone: the host is never contacted, so any guest still
    running on it keeps running with nothing managing it and must be destroyed by hand, and the IP and
    MAC its VMs held are released for reassignment to other VMs. An online node is refused with 409
    whatever force says.

    Args:
        id (UUID):
        force (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Envelope | ErrorResponse | TaskRefEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
        force=force,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = UNSET,
) -> Response[Envelope | ErrorResponse | TaskRefEnvelope]:
    """Remove node

     Removes a node from the cluster. A user VM still blocks removal and is named in the 409; a system VM
    is migrated off the node automatically instead, and the response is 202 with a task tracking that.

    force=true additionally drops the VM records of an **offline** node, for a host that is never coming
    back. This is destructive and cannot be undone: the host is never contacted, so any guest still
    running on it keeps running with nothing managing it and must be destroyed by hand, and the IP and
    MAC its VMs held are released for reassignment to other VMs. An online node is refused with 409
    whatever force says.

    Args:
        id (UUID):
        force (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Envelope | ErrorResponse | TaskRefEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        force=force,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = UNSET,
) -> Envelope | ErrorResponse | TaskRefEnvelope | None:
    """Remove node

     Removes a node from the cluster. A user VM still blocks removal and is named in the 409; a system VM
    is migrated off the node automatically instead, and the response is 202 with a task tracking that.

    force=true additionally drops the VM records of an **offline** node, for a host that is never coming
    back. This is destructive and cannot be undone: the host is never contacted, so any guest still
    running on it keeps running with nothing managing it and must be destroyed by hand, and the IP and
    MAC its VMs held are released for reassignment to other VMs. An online node is refused with 409
    whatever force says.

    Args:
        id (UUID):
        force (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Envelope | ErrorResponse | TaskRefEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            force=force,
        )
    ).parsed
