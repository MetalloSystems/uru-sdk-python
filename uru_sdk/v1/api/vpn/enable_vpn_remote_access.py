from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.enable_vpn_remote_access_body_type_0 import EnableVPNRemoteAccessBodyType0
from ...models.error_response import ErrorResponse
from ...models.vpn_remote_access_envelope import VPNRemoteAccessEnvelope
from ...models.vpn_remote_access_request import VPNRemoteAccessRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/routers/{id}/vpn/remote-access".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, EnableVPNRemoteAccessBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | VPNRemoteAccessEnvelope | None:
    if response.status_code == 200:
        response_200 = VPNRemoteAccessEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | VPNRemoteAccessEnvelope]:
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
    body: EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest,
) -> Response[ErrorResponse | VPNRemoteAccessEnvelope]:
    """Enable or change a VPN gateway's remote access

     Gives the gateway a WireGuard interface for remote-access clients on a pool of its own, routed from
    the router to the gateway. The key pair is made once and kept across changes. 402 without the
    license's vpn feature; 409 when the pool overlaps a network the router reaches otherwise, or would
    move under existing clients.

    Args:
        id (UUID):
        body (EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VPNRemoteAccessEnvelope]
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
    body: EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest,
) -> ErrorResponse | VPNRemoteAccessEnvelope | None:
    """Enable or change a VPN gateway's remote access

     Gives the gateway a WireGuard interface for remote-access clients on a pool of its own, routed from
    the router to the gateway. The key pair is made once and kept across changes. 402 without the
    license's vpn feature; 409 when the pool overlaps a network the router reaches otherwise, or would
    move under existing clients.

    Args:
        id (UUID):
        body (EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VPNRemoteAccessEnvelope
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
    body: EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest,
) -> Response[ErrorResponse | VPNRemoteAccessEnvelope]:
    """Enable or change a VPN gateway's remote access

     Gives the gateway a WireGuard interface for remote-access clients on a pool of its own, routed from
    the router to the gateway. The key pair is made once and kept across changes. 402 without the
    license's vpn feature; 409 when the pool overlaps a network the router reaches otherwise, or would
    move under existing clients.

    Args:
        id (UUID):
        body (EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VPNRemoteAccessEnvelope]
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
    body: EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest,
) -> ErrorResponse | VPNRemoteAccessEnvelope | None:
    """Enable or change a VPN gateway's remote access

     Gives the gateway a WireGuard interface for remote-access clients on a pool of its own, routed from
    the router to the gateway. The key pair is made once and kept across changes. 402 without the
    license's vpn feature; 409 when the pool overlaps a network the router reaches otherwise, or would
    move under existing clients.

    Args:
        id (UUID):
        body (EnableVPNRemoteAccessBodyType0 | VPNRemoteAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VPNRemoteAccessEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
