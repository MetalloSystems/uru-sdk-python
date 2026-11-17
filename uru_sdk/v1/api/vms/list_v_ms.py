from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.vm_list_envelope import VMListEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    include_system: bool | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_system"] = include_system

    params["limit"] = limit

    params["offset"] = offset

    json_cluster_id: str | Unset = UNSET
    if not isinstance(cluster_id, Unset):
        json_cluster_id = str(cluster_id)
    params["cluster_id"] = json_cluster_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/vms",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | VMListEnvelope | None:
    if response.status_code == 200:
        response_200 = VMListEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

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
) -> Response[ErrorResponse | VMListEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    include_system: bool | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> Response[ErrorResponse | VMListEnvelope]:
    """List VMs

    Args:
        include_system (bool | Unset):
        limit (int | Unset):
        offset (int | Unset):
        cluster_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VMListEnvelope]
    """

    kwargs = _get_kwargs(
        include_system=include_system,
        limit=limit,
        offset=offset,
        cluster_id=cluster_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    include_system: bool | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> ErrorResponse | VMListEnvelope | None:
    """List VMs

    Args:
        include_system (bool | Unset):
        limit (int | Unset):
        offset (int | Unset):
        cluster_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VMListEnvelope
    """

    return sync_detailed(
        client=client,
        include_system=include_system,
        limit=limit,
        offset=offset,
        cluster_id=cluster_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    include_system: bool | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> Response[ErrorResponse | VMListEnvelope]:
    """List VMs

    Args:
        include_system (bool | Unset):
        limit (int | Unset):
        offset (int | Unset):
        cluster_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VMListEnvelope]
    """

    kwargs = _get_kwargs(
        include_system=include_system,
        limit=limit,
        offset=offset,
        cluster_id=cluster_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    include_system: bool | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> ErrorResponse | VMListEnvelope | None:
    """List VMs

    Args:
        include_system (bool | Unset):
        limit (int | Unset):
        offset (int | Unset):
        cluster_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VMListEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            include_system=include_system,
            limit=limit,
            offset=offset,
            cluster_id=cluster_id,
        )
    ).parsed
