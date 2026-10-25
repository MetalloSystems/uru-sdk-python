from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.folder_list_envelope import FolderListEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    resource_type: str,
    cluster_id: UUID,
    parent_id: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["resource_type"] = resource_type

    json_cluster_id = str(cluster_id)
    params["cluster_id"] = json_cluster_id

    json_parent_id: str | Unset = UNSET
    if not isinstance(parent_id, Unset):
        json_parent_id = str(parent_id)
    params["parent_id"] = json_parent_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/folders",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | FolderListEnvelope | None:
    if response.status_code == 200:
        response_200 = FolderListEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | FolderListEnvelope]:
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
    parent_id: UUID | Unset = UNSET,
) -> Response[ErrorResponse | FolderListEnvelope]:
    """List folders

    Args:
        resource_type (str):
        cluster_id (UUID):
        parent_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | FolderListEnvelope]
    """

    kwargs = _get_kwargs(
        resource_type=resource_type,
        cluster_id=cluster_id,
        parent_id=parent_id,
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
    parent_id: UUID | Unset = UNSET,
) -> ErrorResponse | FolderListEnvelope | None:
    """List folders

    Args:
        resource_type (str):
        cluster_id (UUID):
        parent_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | FolderListEnvelope
    """

    return sync_detailed(
        client=client,
        resource_type=resource_type,
        cluster_id=cluster_id,
        parent_id=parent_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    cluster_id: UUID,
    parent_id: UUID | Unset = UNSET,
) -> Response[ErrorResponse | FolderListEnvelope]:
    """List folders

    Args:
        resource_type (str):
        cluster_id (UUID):
        parent_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | FolderListEnvelope]
    """

    kwargs = _get_kwargs(
        resource_type=resource_type,
        cluster_id=cluster_id,
        parent_id=parent_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    cluster_id: UUID,
    parent_id: UUID | Unset = UNSET,
) -> ErrorResponse | FolderListEnvelope | None:
    """List folders

    Args:
        resource_type (str):
        cluster_id (UUID):
        parent_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | FolderListEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            resource_type=resource_type,
            cluster_id=cluster_id,
            parent_id=parent_id,
        )
    ).parsed
