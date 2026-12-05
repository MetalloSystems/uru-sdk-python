import sys
import warnings
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.import_datastore_file_request import ImportDatastoreFileRequest
from ...models.task_ref_envelope import TaskRefEnvelope
from ...types import Response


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
    body: ImportDatastoreFileRequest,
) -> dict[str, Any]:
    warnings.warn(
        "POST /datastores/{id}/files/import is deprecated and will be removed from the API",
        DeprecationWarning,
        stacklevel=_caller_level(),
    )
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/datastores/{id}/files/import".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | TaskRefEnvelope | None:
    if response.status_code == 202:
        response_202 = TaskRefEnvelope.from_dict(response.json())

        return response_202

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
) -> Response[ErrorResponse | TaskRefEnvelope]:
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
    body: ImportDatastoreFileRequest,
) -> Response[ErrorResponse | TaskRefEnvelope]:
    """Import a datastore file from a URL (refused)

     Deprecated. Always refused (422): datastore files are no longer served. An image is added from a
    file staged with POST /datastores/{id}/image-uploads, then POST /images with its upload_id, or from
    a URL with POST /images and its url. The answer is the same whether or not the datastore exists or
    the caller can read it.

    Args:
        id (UUID):
        body (ImportDatastoreFileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TaskRefEnvelope]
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
    body: ImportDatastoreFileRequest,
) -> ErrorResponse | TaskRefEnvelope | None:
    """Import a datastore file from a URL (refused)

     Deprecated. Always refused (422): datastore files are no longer served. An image is added from a
    file staged with POST /datastores/{id}/image-uploads, then POST /images with its upload_id, or from
    a URL with POST /images and its url. The answer is the same whether or not the datastore exists or
    the caller can read it.

    Args:
        id (UUID):
        body (ImportDatastoreFileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TaskRefEnvelope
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
    body: ImportDatastoreFileRequest,
) -> Response[ErrorResponse | TaskRefEnvelope]:
    """Import a datastore file from a URL (refused)

     Deprecated. Always refused (422): datastore files are no longer served. An image is added from a
    file staged with POST /datastores/{id}/image-uploads, then POST /images with its upload_id, or from
    a URL with POST /images and its url. The answer is the same whether or not the datastore exists or
    the caller can read it.

    Args:
        id (UUID):
        body (ImportDatastoreFileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TaskRefEnvelope]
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
    body: ImportDatastoreFileRequest,
) -> ErrorResponse | TaskRefEnvelope | None:
    """Import a datastore file from a URL (refused)

     Deprecated. Always refused (422): datastore files are no longer served. An image is added from a
    file staged with POST /datastores/{id}/image-uploads, then POST /images with its upload_id, or from
    a URL with POST /images and its url. The answer is the same whether or not the datastore exists or
    the caller can read it.

    Args:
        id (UUID):
        body (ImportDatastoreFileRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TaskRefEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
