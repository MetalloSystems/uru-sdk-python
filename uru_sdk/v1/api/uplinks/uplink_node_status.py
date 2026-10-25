from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.uplink_node_status_envelope import UplinkNodeStatusEnvelope
from ...types import Response


def _get_kwargs(
    id: UUID,
    node_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/uplinks/{id}/nodes/{node_id}/status".format(
            id=quote(str(id), safe=""),
            node_id=quote(str(node_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | UplinkNodeStatusEnvelope | None:
    if response.status_code == 200:
        response_200 = UplinkNodeStatusEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | UplinkNodeStatusEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    node_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | UplinkNodeStatusEnvelope]:
    """Live bond status of a node on an uplink

    Args:
        id (UUID):
        node_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | UplinkNodeStatusEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        node_id=node_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    node_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | UplinkNodeStatusEnvelope | None:
    """Live bond status of a node on an uplink

    Args:
        id (UUID):
        node_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | UplinkNodeStatusEnvelope
    """

    return sync_detailed(
        id=id,
        node_id=node_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    node_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | UplinkNodeStatusEnvelope]:
    """Live bond status of a node on an uplink

    Args:
        id (UUID):
        node_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | UplinkNodeStatusEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        node_id=node_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    node_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | UplinkNodeStatusEnvelope | None:
    """Live bond status of a node on an uplink

    Args:
        id (UUID):
        node_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | UplinkNodeStatusEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            node_id=node_id,
            client=client,
        )
    ).parsed
