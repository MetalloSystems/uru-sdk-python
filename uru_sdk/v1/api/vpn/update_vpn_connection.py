from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.update_vpn_connection_body_type_0 import UpdateVPNConnectionBodyType0
from ...models.vpn_connection_envelope import VPNConnectionEnvelope
from ...models.vpn_connection_request import VPNConnectionRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    connection_id: UUID,
    *,
    body: UpdateVPNConnectionBodyType0 | VPNConnectionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/routers/{id}/vpn/connections/{connection_id}".format(
            id=quote(str(id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    if isinstance(body, UpdateVPNConnectionBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | VPNConnectionEnvelope | None:
    if response.status_code == 200:
        response_200 = VPNConnectionEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | VPNConnectionEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateVPNConnectionBodyType0 | VPNConnectionRequest,
) -> Response[ErrorResponse | VPNConnectionEnvelope]:
    """Replace a VPN connection

    Args:
        id (UUID):
        connection_id (UUID):
        body (UpdateVPNConnectionBodyType0 | VPNConnectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VPNConnectionEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        connection_id=connection_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateVPNConnectionBodyType0 | VPNConnectionRequest,
) -> ErrorResponse | VPNConnectionEnvelope | None:
    """Replace a VPN connection

    Args:
        id (UUID):
        connection_id (UUID):
        body (UpdateVPNConnectionBodyType0 | VPNConnectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VPNConnectionEnvelope
    """

    return sync_detailed(
        id=id,
        connection_id=connection_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateVPNConnectionBodyType0 | VPNConnectionRequest,
) -> Response[ErrorResponse | VPNConnectionEnvelope]:
    """Replace a VPN connection

    Args:
        id (UUID):
        connection_id (UUID):
        body (UpdateVPNConnectionBodyType0 | VPNConnectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VPNConnectionEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        connection_id=connection_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateVPNConnectionBodyType0 | VPNConnectionRequest,
) -> ErrorResponse | VPNConnectionEnvelope | None:
    """Replace a VPN connection

    Args:
        id (UUID):
        connection_id (UUID):
        body (UpdateVPNConnectionBodyType0 | VPNConnectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VPNConnectionEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            connection_id=connection_id,
            client=client,
            body=body,
        )
    ).parsed
