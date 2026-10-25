from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.guest_file_envelope import GuestFileEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    path: str,
    encoding: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Uru-Guest-Credentials"] = uru_guest_credentials

    params: dict[str, Any] = {}

    params["path"] = path

    params["encoding"] = encoding

    params["include_system"] = include_system

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/vms/{id}/guest/files".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GuestFileEnvelope | None:
    if response.status_code == 200:
        response_200 = GuestFileEnvelope.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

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
) -> Response[ErrorResponse | GuestFileEnvelope]:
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
    path: str,
    encoding: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> Response[ErrorResponse | GuestFileEnvelope]:
    """Read a file from the guest

    Args:
        id (UUID):
        path (str):
        encoding (str | Unset):
        include_system (bool | Unset):
        uru_guest_credentials (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GuestFileEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        path=path,
        encoding=encoding,
        include_system=include_system,
        uru_guest_credentials=uru_guest_credentials,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    path: str,
    encoding: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> ErrorResponse | GuestFileEnvelope | None:
    """Read a file from the guest

    Args:
        id (UUID):
        path (str):
        encoding (str | Unset):
        include_system (bool | Unset):
        uru_guest_credentials (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GuestFileEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
        path=path,
        encoding=encoding,
        include_system=include_system,
        uru_guest_credentials=uru_guest_credentials,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    path: str,
    encoding: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> Response[ErrorResponse | GuestFileEnvelope]:
    """Read a file from the guest

    Args:
        id (UUID):
        path (str):
        encoding (str | Unset):
        include_system (bool | Unset):
        uru_guest_credentials (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GuestFileEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        path=path,
        encoding=encoding,
        include_system=include_system,
        uru_guest_credentials=uru_guest_credentials,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    path: str,
    encoding: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> ErrorResponse | GuestFileEnvelope | None:
    """Read a file from the guest

    Args:
        id (UUID):
        path (str):
        encoding (str | Unset):
        include_system (bool | Unset):
        uru_guest_credentials (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GuestFileEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            path=path,
            encoding=encoding,
            include_system=include_system,
            uru_guest_credentials=uru_guest_credentials,
        )
    ).parsed
