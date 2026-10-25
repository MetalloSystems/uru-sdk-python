from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.folder_tree_envelope import FolderTreeEnvelope
from ...types import UNSET, Response


def _get_kwargs(
    *,
    resource_type: str,
    cluster_id: UUID,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["resource_type"] = resource_type

    json_cluster_id = str(cluster_id)
    params["cluster_id"] = json_cluster_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/folders/tree",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | FolderTreeEnvelope | None:
    if response.status_code == 200:
        response_200 = FolderTreeEnvelope.from_dict(response.json())

        return response_200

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
) -> Response[ErrorResponse | FolderTreeEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    cluster_id: UUID,
) -> Response[ErrorResponse | FolderTreeEnvelope]:
    """Get the folder tree

    Args:
        resource_type (str):
        cluster_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | FolderTreeEnvelope]
    """

    kwargs = _get_kwargs(
        resource_type=resource_type,
        cluster_id=cluster_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    cluster_id: UUID,
) -> ErrorResponse | FolderTreeEnvelope | None:
    """Get the folder tree

    Args:
        resource_type (str):
        cluster_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | FolderTreeEnvelope
    """

    return sync_detailed(
        client=client,
        resource_type=resource_type,
        cluster_id=cluster_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    cluster_id: UUID,
) -> Response[ErrorResponse | FolderTreeEnvelope]:
    """Get the folder tree

    Args:
        resource_type (str):
        cluster_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | FolderTreeEnvelope]
    """

    kwargs = _get_kwargs(
        resource_type=resource_type,
        cluster_id=cluster_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    cluster_id: UUID,
) -> ErrorResponse | FolderTreeEnvelope | None:
    """Get the folder tree

    Args:
        resource_type (str):
        cluster_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | FolderTreeEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            resource_type=resource_type,
            cluster_id=cluster_id,
        )
    ).parsed
