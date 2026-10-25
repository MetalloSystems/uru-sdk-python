from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.backup_interface_list_envelope import BackupInterfaceListEnvelope
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    bid: UUID,
    *,
    include_system: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_system"] = include_system

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/backups/{bid}/interfaces".format(
            bid=quote(str(bid), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BackupInterfaceListEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = BackupInterfaceListEnvelope.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BackupInterfaceListEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    bid: UUID,
    *,
    client: AuthenticatedClient,
    include_system: bool | Unset = UNSET,
) -> Response[BackupInterfaceListEnvelope | ErrorResponse]:
    """List backup interfaces

    Args:
        bid (UUID):
        include_system (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BackupInterfaceListEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        bid=bid,
        include_system=include_system,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    bid: UUID,
    *,
    client: AuthenticatedClient,
    include_system: bool | Unset = UNSET,
) -> BackupInterfaceListEnvelope | ErrorResponse | None:
    """List backup interfaces

    Args:
        bid (UUID):
        include_system (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BackupInterfaceListEnvelope | ErrorResponse
    """

    return sync_detailed(
        bid=bid,
        client=client,
        include_system=include_system,
    ).parsed


async def asyncio_detailed(
    bid: UUID,
    *,
    client: AuthenticatedClient,
    include_system: bool | Unset = UNSET,
) -> Response[BackupInterfaceListEnvelope | ErrorResponse]:
    """List backup interfaces

    Args:
        bid (UUID):
        include_system (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BackupInterfaceListEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        bid=bid,
        include_system=include_system,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    bid: UUID,
    *,
    client: AuthenticatedClient,
    include_system: bool | Unset = UNSET,
) -> BackupInterfaceListEnvelope | ErrorResponse | None:
    """List backup interfaces

    Args:
        bid (UUID):
        include_system (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BackupInterfaceListEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            bid=bid,
            client=client,
            include_system=include_system,
        )
    ).parsed
