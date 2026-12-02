from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.image_list_envelope import ImageListEnvelope
from ...models.list_images_kind import ListImagesKind
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    cluster_id: UUID | Unset = UNSET,
    kind: ListImagesKind | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cluster_id: str | Unset = UNSET
    if not isinstance(cluster_id, Unset):
        json_cluster_id = str(cluster_id)
    params["cluster_id"] = json_cluster_id

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/images",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ImageListEnvelope | None:
    if response.status_code == 200:
        response_200 = ImageListEnvelope.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | ImageListEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    cluster_id: UUID | Unset = UNSET,
    kind: ListImagesKind | Unset = UNSET,
) -> Response[ErrorResponse | ImageListEnvelope]:
    """List images

    Args:
        cluster_id (UUID | Unset):
        kind (ListImagesKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ImageListEnvelope]
    """

    kwargs = _get_kwargs(
        cluster_id=cluster_id,
        kind=kind,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    cluster_id: UUID | Unset = UNSET,
    kind: ListImagesKind | Unset = UNSET,
) -> ErrorResponse | ImageListEnvelope | None:
    """List images

    Args:
        cluster_id (UUID | Unset):
        kind (ListImagesKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ImageListEnvelope
    """

    return sync_detailed(
        client=client,
        cluster_id=cluster_id,
        kind=kind,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    cluster_id: UUID | Unset = UNSET,
    kind: ListImagesKind | Unset = UNSET,
) -> Response[ErrorResponse | ImageListEnvelope]:
    """List images

    Args:
        cluster_id (UUID | Unset):
        kind (ListImagesKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ImageListEnvelope]
    """

    kwargs = _get_kwargs(
        cluster_id=cluster_id,
        kind=kind,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    cluster_id: UUID | Unset = UNSET,
    kind: ListImagesKind | Unset = UNSET,
) -> ErrorResponse | ImageListEnvelope | None:
    """List images

    Args:
        cluster_id (UUID | Unset):
        kind (ListImagesKind | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ImageListEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            cluster_id=cluster_id,
            kind=kind,
        )
    ).parsed
