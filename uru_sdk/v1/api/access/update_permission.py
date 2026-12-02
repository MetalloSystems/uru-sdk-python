from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.permission_change import PermissionChange
from ...models.permission_envelope import PermissionEnvelope
from ...models.update_permission_body_type_0 import UpdatePermissionBodyType0
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: PermissionChange | UpdatePermissionBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/permissions/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, UpdatePermissionBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PermissionEnvelope | None:
    if response.status_code == 200:
        response_200 = PermissionEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | PermissionEnvelope]:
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
    body: PermissionChange | UpdatePermissionBodyType0,
) -> Response[ErrorResponse | PermissionEnvelope]:
    """Change a permission

     Changes the role a permission gives or whether it propagates, under the rules POST /permissions
    applies, to both what it gave and what it gives.

    Args:
        id (UUID):
        body (PermissionChange | UpdatePermissionBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PermissionEnvelope]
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
    body: PermissionChange | UpdatePermissionBodyType0,
) -> ErrorResponse | PermissionEnvelope | None:
    """Change a permission

     Changes the role a permission gives or whether it propagates, under the rules POST /permissions
    applies, to both what it gave and what it gives.

    Args:
        id (UUID):
        body (PermissionChange | UpdatePermissionBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PermissionEnvelope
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
    body: PermissionChange | UpdatePermissionBodyType0,
) -> Response[ErrorResponse | PermissionEnvelope]:
    """Change a permission

     Changes the role a permission gives or whether it propagates, under the rules POST /permissions
    applies, to both what it gave and what it gives.

    Args:
        id (UUID):
        body (PermissionChange | UpdatePermissionBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PermissionEnvelope]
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
    body: PermissionChange | UpdatePermissionBodyType0,
) -> ErrorResponse | PermissionEnvelope | None:
    """Change a permission

     Changes the role a permission gives or whether it propagates, under the rules POST /permissions
    applies, to both what it gave and what it gives.

    Args:
        id (UUID):
        body (PermissionChange | UpdatePermissionBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PermissionEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
