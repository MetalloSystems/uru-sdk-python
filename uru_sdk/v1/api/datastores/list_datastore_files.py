import sys
import warnings
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.datastore_file_list_envelope import DatastoreFileListEnvelope
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _caller_level() -> int:
    """The stacklevel, seen from _get_kwargs, of the first frame outside this package."""
    package = __name__.split(".api.")[0]
    frame = sys._getframe(1)
    level = 1
    while frame.f_back is not None and frame.f_globals.get("__name__", "").startswith(package):
        frame = frame.f_back
        level += 1
    return level


def _get_kwargs(
    id: UUID,
    *,
    path: str | Unset = UNSET,
    node_id: UUID | Unset = UNSET,
) -> dict[str, Any]:
    warnings.warn(
        "GET /datastores/{id}/files is deprecated and will be removed from the API",
        DeprecationWarning,
        stacklevel=_caller_level(),
    )

    params: dict[str, Any] = {}

    params["path"] = path

    json_node_id: str | Unset = UNSET
    if not isinstance(node_id, Unset):
        json_node_id = str(node_id)
    params["node_id"] = json_node_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/datastores/{id}/files".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatastoreFileListEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = DatastoreFileListEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatastoreFileListEnvelope | ErrorResponse]:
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
    path: str | Unset = UNSET,
    node_id: UUID | Unset = UNSET,
) -> Response[DatastoreFileListEnvelope | ErrorResponse]:
    """List datastore files (refused)

     Deprecated. Always refused (422): datastore files are no longer served. An image is added from a
    file staged with POST /datastores/{id}/image-uploads, then POST /images with its upload_id. The
    answer is the same whether or not the datastore exists or the caller can read it.

    Args:
        id (UUID):
        path (str | Unset):
        node_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatastoreFileListEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        path=path,
        node_id=node_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    path: str | Unset = UNSET,
    node_id: UUID | Unset = UNSET,
) -> DatastoreFileListEnvelope | ErrorResponse | None:
    """List datastore files (refused)

     Deprecated. Always refused (422): datastore files are no longer served. An image is added from a
    file staged with POST /datastores/{id}/image-uploads, then POST /images with its upload_id. The
    answer is the same whether or not the datastore exists or the caller can read it.

    Args:
        id (UUID):
        path (str | Unset):
        node_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatastoreFileListEnvelope | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        path=path,
        node_id=node_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    path: str | Unset = UNSET,
    node_id: UUID | Unset = UNSET,
) -> Response[DatastoreFileListEnvelope | ErrorResponse]:
    """List datastore files (refused)

     Deprecated. Always refused (422): datastore files are no longer served. An image is added from a
    file staged with POST /datastores/{id}/image-uploads, then POST /images with its upload_id. The
    answer is the same whether or not the datastore exists or the caller can read it.

    Args:
        id (UUID):
        path (str | Unset):
        node_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatastoreFileListEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        path=path,
        node_id=node_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    path: str | Unset = UNSET,
    node_id: UUID | Unset = UNSET,
) -> DatastoreFileListEnvelope | ErrorResponse | None:
    """List datastore files (refused)

     Deprecated. Always refused (422): datastore files are no longer served. An image is added from a
    file staged with POST /datastores/{id}/image-uploads, then POST /images with its upload_id. The
    answer is the same whether or not the datastore exists or the caller can read it.

    Args:
        id (UUID):
        path (str | Unset):
        node_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatastoreFileListEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            path=path,
            node_id=node_id,
        )
    ).parsed
