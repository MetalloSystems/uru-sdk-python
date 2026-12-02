from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_permission_body_type_0 import CreatePermissionBodyType0
from ...models.error_response import ErrorResponse
from ...models.permission_envelope import PermissionEnvelope
from ...models.permission_request import PermissionRequest
from ...types import Response


def _get_kwargs(
    *,
    body: CreatePermissionBodyType0 | PermissionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/permissions",
    }

    if isinstance(body, CreatePermissionBodyType0):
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
    *,
    client: AuthenticatedClient,
    body: CreatePermissionBodyType0 | PermissionRequest,
) -> Response[ErrorResponse | PermissionEnvelope]:
    """Give a permission

     Gives a principal a role on an object. The caller needs permission.manage on the object and must
    itself hold, wherever the change moves anyone's access, every privilege that access gave before and
    gives after. Nobody but a Fleet Admin changes their own permissions or those of a group they are in.
    A built-in role is given on the whole fleet only, propagating.

    Args:
        body (CreatePermissionBodyType0 | PermissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PermissionEnvelope]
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
    body: CreatePermissionBodyType0 | PermissionRequest,
) -> ErrorResponse | PermissionEnvelope | None:
    """Give a permission

     Gives a principal a role on an object. The caller needs permission.manage on the object and must
    itself hold, wherever the change moves anyone's access, every privilege that access gave before and
    gives after. Nobody but a Fleet Admin changes their own permissions or those of a group they are in.
    A built-in role is given on the whole fleet only, propagating.

    Args:
        body (CreatePermissionBodyType0 | PermissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PermissionEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreatePermissionBodyType0 | PermissionRequest,
) -> Response[ErrorResponse | PermissionEnvelope]:
    """Give a permission

     Gives a principal a role on an object. The caller needs permission.manage on the object and must
    itself hold, wherever the change moves anyone's access, every privilege that access gave before and
    gives after. Nobody but a Fleet Admin changes their own permissions or those of a group they are in.
    A built-in role is given on the whole fleet only, propagating.

    Args:
        body (CreatePermissionBodyType0 | PermissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PermissionEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreatePermissionBodyType0 | PermissionRequest,
) -> ErrorResponse | PermissionEnvelope | None:
    """Give a permission

     Gives a principal a role on an object. The caller needs permission.manage on the object and must
    itself hold, wherever the change moves anyone's access, every privilege that access gave before and
    gives after. Nobody but a Fleet Admin changes their own permissions or those of a group they are in.
    A built-in role is given on the whole fleet only, propagating.

    Args:
        body (CreatePermissionBodyType0 | PermissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PermissionEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
