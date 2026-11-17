from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.envelope import Envelope
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/clusters/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Envelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = Envelope.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Envelope | ErrorResponse]:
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
) -> Response[Envelope | ErrorResponse]:
    """Delete cluster

     Fleet scope only, regardless of any cluster-scoped cluster.manage binding. Refused with 409 while
    the cluster still holds nodes, networks, routers, uplinks, datastores, folders or reserved IPs,
    naming one kind that is still there (removing it and retrying may surface another); while it is the
    deployment's only cluster; and for the cluster this control process started with. The gateways of
    routers that have left the cluster are taken down first, and a gateway the SDN does not let go
    refuses the delete with 409 naming its router.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Envelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Envelope | ErrorResponse | None:
    """Delete cluster

     Fleet scope only, regardless of any cluster-scoped cluster.manage binding. Refused with 409 while
    the cluster still holds nodes, networks, routers, uplinks, datastores, folders or reserved IPs,
    naming one kind that is still there (removing it and retrying may surface another); while it is the
    deployment's only cluster; and for the cluster this control process started with. The gateways of
    routers that have left the cluster are taken down first, and a gateway the SDN does not let go
    refuses the delete with 409 naming its router.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Envelope | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Envelope | ErrorResponse]:
    """Delete cluster

     Fleet scope only, regardless of any cluster-scoped cluster.manage binding. Refused with 409 while
    the cluster still holds nodes, networks, routers, uplinks, datastores, folders or reserved IPs,
    naming one kind that is still there (removing it and retrying may surface another); while it is the
    deployment's only cluster; and for the cluster this control process started with. The gateways of
    routers that have left the cluster are taken down first, and a gateway the SDN does not let go
    refuses the delete with 409 naming its router.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Envelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Envelope | ErrorResponse | None:
    """Delete cluster

     Fleet scope only, regardless of any cluster-scoped cluster.manage binding. Refused with 409 while
    the cluster still holds nodes, networks, routers, uplinks, datastores, folders or reserved IPs,
    naming one kind that is still there (removing it and retrying may surface another); while it is the
    deployment's only cluster; and for the cluster this control process started with. The gateways of
    routers that have left the cluster are taken down first, and a gateway the SDN does not let go
    refuses the delete with 409 naming its router.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Envelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
