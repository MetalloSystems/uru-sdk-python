from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_role_body_type_0 import CreateRoleBodyType0
from ...models.error_response import ErrorResponse
from ...models.role_envelope import RoleEnvelope
from ...models.role_request import RoleRequest
from ...types import Response


def _get_kwargs(
    *,
    body: CreateRoleBodyType0 | RoleRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/roles",
    }

    if isinstance(body, CreateRoleBodyType0):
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
    *,
    client: AuthenticatedClient,
    body: CreateRoleBodyType0 | RoleRequest,
) -> Response[ErrorResponse | RoleEnvelope]:
    """Create a role

     A custom role with the privileges listed. Every privilege must be one the caller holds on the whole
    fleet, and every privilege one of them requires must be listed too. An empty list is a No Access
    role.

    Args:
        body (CreateRoleBodyType0 | RoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RoleEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateRoleBodyType0 | RoleRequest,
) -> ErrorResponse | RoleEnvelope | None:
    """Create a role

     A custom role with the privileges listed. Every privilege must be one the caller holds on the whole
    fleet, and every privilege one of them requires must be listed too. An empty list is a No Access
    role.

    Args:
        body (CreateRoleBodyType0 | RoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RoleEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateRoleBodyType0 | RoleRequest,
) -> Response[ErrorResponse | RoleEnvelope]:
    """Create a role

     A custom role with the privileges listed. Every privilege must be one the caller holds on the whole
    fleet, and every privilege one of them requires must be listed too. An empty list is a No Access
    role.

    Args:
        body (CreateRoleBodyType0 | RoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RoleEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateRoleBodyType0 | RoleRequest,
) -> ErrorResponse | RoleEnvelope | None:
    """Create a role

     A custom role with the privileges listed. Every privilege must be one the caller holds on the whole
    fleet, and every privilege one of them requires must be listed too. An empty list is a No Access
    role.

    Args:
        body (CreateRoleBodyType0 | RoleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RoleEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
