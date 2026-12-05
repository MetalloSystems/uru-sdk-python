import sys
import warnings
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.datastore_upload_envelope import DatastoreUploadEnvelope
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
    upload_id: UUID,
    *,
    node_id: UUID | Unset = UNSET,
) -> dict[str, Any]:
    warnings.warn(
        "POST /datastores/{id}/files/uploads/{upload_id}/complete is deprecated and will be removed from the API",
        DeprecationWarning,
        stacklevel=_caller_level(),
    )

    params: dict[str, Any] = {}

    json_node_id: str | Unset = UNSET
    if not isinstance(node_id, Unset):
        json_node_id = str(node_id)
    params["node_id"] = json_node_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/datastores/{id}/files/uploads/{upload_id}/complete".format(
            id=quote(str(id), safe=""),
            upload_id=quote(str(upload_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatastoreUploadEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = DatastoreUploadEnvelope.from_dict(response.json())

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
) -> Response[DatastoreUploadEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    upload_id: UUID,
    *,
    client: AuthenticatedClient,
    node_id: UUID | Unset = UNSET,
) -> Response[DatastoreUploadEnvelope | ErrorResponse]:
    """Complete a datastore upload (refused)

     Deprecated. Always refused (422): datastore files are no longer served. Complete an image's upload
    with POST /datastores/{id}/image-uploads/{upload_id}/complete. The answer is the same whether or not
    the datastore exists or the caller can read it.

    Args:
        id (UUID):
        upload_id (UUID):
        node_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatastoreUploadEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        upload_id=upload_id,
        node_id=node_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    upload_id: UUID,
    *,
    client: AuthenticatedClient,
    node_id: UUID | Unset = UNSET,
) -> DatastoreUploadEnvelope | ErrorResponse | None:
    """Complete a datastore upload (refused)

     Deprecated. Always refused (422): datastore files are no longer served. Complete an image's upload
    with POST /datastores/{id}/image-uploads/{upload_id}/complete. The answer is the same whether or not
    the datastore exists or the caller can read it.

    Args:
        id (UUID):
        upload_id (UUID):
        node_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatastoreUploadEnvelope | ErrorResponse
    """

    return sync_detailed(
        id=id,
        upload_id=upload_id,
        client=client,
        node_id=node_id,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    upload_id: UUID,
    *,
    client: AuthenticatedClient,
    node_id: UUID | Unset = UNSET,
) -> Response[DatastoreUploadEnvelope | ErrorResponse]:
    """Complete a datastore upload (refused)

     Deprecated. Always refused (422): datastore files are no longer served. Complete an image's upload
    with POST /datastores/{id}/image-uploads/{upload_id}/complete. The answer is the same whether or not
    the datastore exists or the caller can read it.

    Args:
        id (UUID):
        upload_id (UUID):
        node_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatastoreUploadEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        upload_id=upload_id,
        node_id=node_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    upload_id: UUID,
    *,
    client: AuthenticatedClient,
    node_id: UUID | Unset = UNSET,
) -> DatastoreUploadEnvelope | ErrorResponse | None:
    """Complete a datastore upload (refused)

     Deprecated. Always refused (422): datastore files are no longer served. Complete an image's upload
    with POST /datastores/{id}/image-uploads/{upload_id}/complete. The answer is the same whether or not
    the datastore exists or the caller can read it.

    Args:
        id (UUID):
        upload_id (UUID):
        node_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatastoreUploadEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            upload_id=upload_id,
            client=client,
            node_id=node_id,
        )
    ).parsed
