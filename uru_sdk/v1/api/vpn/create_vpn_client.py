from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_vpn_client_body_type_0 import CreateVPNClientBodyType0
from ...models.error_response import ErrorResponse
from ...models.vpn_client_created_envelope import VPNClientCreatedEnvelope
from ...models.vpn_client_request import VPNClientRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: CreateVPNClientBodyType0 | VPNClientRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/routers/{id}/vpn/remote-access/clients".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, CreateVPNClientBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | VPNClientCreatedEnvelope | None:
    if response.status_code == 200:
        response_200 = VPNClientCreatedEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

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
) -> Response[ErrorResponse | VPNClientCreatedEnvelope]:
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
    body: CreateVPNClientBodyType0 | VPNClientRequest,
) -> Response[ErrorResponse | VPNClientCreatedEnvelope]:
    """Create a remote-access client

     Adds a named WireGuard client on the next free pool address. Without public_key a key pair is
    generated and the private key is returned in the config this once: it is never stored, and no later
    read returns it. 404 when the gateway has no remote access; 409 when the name is taken or the pool
    is full.

    Args:
        id (UUID):
        body (CreateVPNClientBodyType0 | VPNClientRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VPNClientCreatedEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateVPNClientBodyType0 | VPNClientRequest,
) -> ErrorResponse | VPNClientCreatedEnvelope | None:
    """Create a remote-access client

     Adds a named WireGuard client on the next free pool address. Without public_key a key pair is
    generated and the private key is returned in the config this once: it is never stored, and no later
    read returns it. 404 when the gateway has no remote access; 409 when the name is taken or the pool
    is full.

    Args:
        id (UUID):
        body (CreateVPNClientBodyType0 | VPNClientRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VPNClientCreatedEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateVPNClientBodyType0 | VPNClientRequest,
) -> Response[ErrorResponse | VPNClientCreatedEnvelope]:
    """Create a remote-access client

     Adds a named WireGuard client on the next free pool address. Without public_key a key pair is
    generated and the private key is returned in the config this once: it is never stored, and no later
    read returns it. 404 when the gateway has no remote access; 409 when the name is taken or the pool
    is full.

    Args:
        id (UUID):
        body (CreateVPNClientBodyType0 | VPNClientRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VPNClientCreatedEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateVPNClientBodyType0 | VPNClientRequest,
) -> ErrorResponse | VPNClientCreatedEnvelope | None:
    """Create a remote-access client

     Adds a named WireGuard client on the next free pool address. Without public_key a key pair is
    generated and the private key is returned in the config this once: it is never stored, and no later
    read returns it. 404 when the gateway has no remote access; 409 when the name is taken or the pool
    is full.

    Args:
        id (UUID):
        body (CreateVPNClientBodyType0 | VPNClientRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VPNClientCreatedEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
