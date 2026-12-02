from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.enable_vpn_body_type_0 import EnableVPNBodyType0
from ...models.enable_vpn_request import EnableVPNRequest
from ...models.error_response import ErrorResponse
from ...models.vpn_gateway_envelope import VPNGatewayEnvelope
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: EnableVPNBodyType0 | EnableVPNRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/routers/{id}/vpn".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, EnableVPNBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | VPNGatewayEnvelope | None:
    if response.status_code == 202:
        response_202 = VPNGatewayEnvelope.from_dict(response.json())

        return response_202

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
) -> Response[ErrorResponse | VPNGatewayEnvelope]:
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
    body: EnableVPNBodyType0 | EnableVPNRequest,
) -> Response[ErrorResponse | VPNGatewayEnvelope]:
    """Enable a router's VPN gateway

     Claims the gateway's public address on the external network (the router's gateway network unless
    another is given) and deploys its appliance in the background. 402 without the license's vpn
    feature; 422 without control's encryption_key (which seals the VPN's keys, so every VPN route
    answers 422 without it) or when a node that carries the external network runs an image without the
    VPN appliance.

    Args:
        id (UUID):
        body (EnableVPNBodyType0 | EnableVPNRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VPNGatewayEnvelope]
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
    body: EnableVPNBodyType0 | EnableVPNRequest,
) -> ErrorResponse | VPNGatewayEnvelope | None:
    """Enable a router's VPN gateway

     Claims the gateway's public address on the external network (the router's gateway network unless
    another is given) and deploys its appliance in the background. 402 without the license's vpn
    feature; 422 without control's encryption_key (which seals the VPN's keys, so every VPN route
    answers 422 without it) or when a node that carries the external network runs an image without the
    VPN appliance.

    Args:
        id (UUID):
        body (EnableVPNBodyType0 | EnableVPNRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VPNGatewayEnvelope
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
    body: EnableVPNBodyType0 | EnableVPNRequest,
) -> Response[ErrorResponse | VPNGatewayEnvelope]:
    """Enable a router's VPN gateway

     Claims the gateway's public address on the external network (the router's gateway network unless
    another is given) and deploys its appliance in the background. 402 without the license's vpn
    feature; 422 without control's encryption_key (which seals the VPN's keys, so every VPN route
    answers 422 without it) or when a node that carries the external network runs an image without the
    VPN appliance.

    Args:
        id (UUID):
        body (EnableVPNBodyType0 | EnableVPNRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VPNGatewayEnvelope]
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
    body: EnableVPNBodyType0 | EnableVPNRequest,
) -> ErrorResponse | VPNGatewayEnvelope | None:
    """Enable a router's VPN gateway

     Claims the gateway's public address on the external network (the router's gateway network unless
    another is given) and deploys its appliance in the background. 402 without the license's vpn
    feature; 422 without control's encryption_key (which seals the VPN's keys, so every VPN route
    answers 422 without it) or when a node that carries the external network runs an image without the
    VPN appliance.

    Args:
        id (UUID):
        body (EnableVPNBodyType0 | EnableVPNRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VPNGatewayEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
