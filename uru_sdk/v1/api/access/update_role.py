from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.role_envelope import RoleEnvelope
from ...models.role_request import RoleRequest
from ...models.update_role_body_type_0 import UpdateRoleBodyType0
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: RoleRequest | UpdateRoleBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/roles/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, UpdateRoleBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | RoleEnvelope | None:
    if response.status_code == 200:
        response_200 = RoleEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | RoleEnvelope]:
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
    body: RoleRequest | UpdateRoleBodyType0,
) -> Response[ErrorResponse | RoleEnvelope]:
    """Change a role

     Replaces a custom role's name, description and privileges. A role any permission gives changes
    access everywhere it is given, so only a Fleet Admin changes one in use. The built-in roles cannot
    be changed.

    Args:
        id (UUID):
        body (RoleRequest | UpdateRoleBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RoleEnvelope]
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
    body: RoleRequest | UpdateRoleBodyType0,
) -> ErrorResponse | RoleEnvelope | None:
    """Change a role

     Replaces a custom role's name, description and privileges. A role any permission gives changes
    access everywhere it is given, so only a Fleet Admin changes one in use. The built-in roles cannot
    be changed.

    Args:
        id (UUID):
        body (RoleRequest | UpdateRoleBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RoleEnvelope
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
    body: RoleRequest | UpdateRoleBodyType0,
) -> Response[ErrorResponse | RoleEnvelope]:
    """Change a role

     Replaces a custom role's name, description and privileges. A role any permission gives changes
    access everywhere it is given, so only a Fleet Admin changes one in use. The built-in roles cannot
    be changed.

    Args:
        id (UUID):
        body (RoleRequest | UpdateRoleBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RoleEnvelope]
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
    body: RoleRequest | UpdateRoleBodyType0,
) -> ErrorResponse | RoleEnvelope | None:
    """Change a role

     Replaces a custom role's name, description and privileges. A role any permission gives changes
    access everywhere it is given, so only a Fleet Admin changes one in use. The built-in roles cannot
    be changed.

    Args:
        id (UUID):
        body (RoleRequest | UpdateRoleBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RoleEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
