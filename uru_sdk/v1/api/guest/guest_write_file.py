from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.guest_file_write_envelope import GuestFileWriteEnvelope
from ...models.guest_write_file_request import GuestWriteFileRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: GuestWriteFileRequest,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Uru-Guest-Credentials"] = uru_guest_credentials

    params: dict[str, Any] = {}

    params["include_system"] = include_system

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/vms/{id}/guest/files".format(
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
) -> ErrorResponse | GuestFileWriteEnvelope | None:
    if response.status_code == 200:
        response_200 = GuestFileWriteEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | GuestFileWriteEnvelope]:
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
    body: GuestWriteFileRequest,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> Response[ErrorResponse | GuestFileWriteEnvelope]:
    """Write a file in the guest

    Args:
        id (UUID):
        include_system (bool | Unset):
        uru_guest_credentials (str):
        body (GuestWriteFileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GuestFileWriteEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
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
    body: GuestWriteFileRequest,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> ErrorResponse | GuestFileWriteEnvelope | None:
    """Write a file in the guest

    Args:
        id (UUID):
        include_system (bool | Unset):
        uru_guest_credentials (str):
        body (GuestWriteFileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GuestFileWriteEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        include_system=include_system,
        uru_guest_credentials=uru_guest_credentials,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: GuestWriteFileRequest,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> Response[ErrorResponse | GuestFileWriteEnvelope]:
    """Write a file in the guest

    Args:
        id (UUID):
        include_system (bool | Unset):
        uru_guest_credentials (str):
        body (GuestWriteFileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GuestFileWriteEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        include_system=include_system,
        uru_guest_credentials=uru_guest_credentials,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: GuestWriteFileRequest,
    include_system: bool | Unset = UNSET,
    uru_guest_credentials: str,
) -> ErrorResponse | GuestFileWriteEnvelope | None:
    """Write a file in the guest

    Args:
        id (UUID):
        include_system (bool | Unset):
        uru_guest_credentials (str):
        body (GuestWriteFileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GuestFileWriteEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            include_system=include_system,
            uru_guest_credentials=uru_guest_credentials,
        )
    ).parsed
