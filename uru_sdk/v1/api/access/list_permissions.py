from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.permission_list_envelope import PermissionListEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    object_id: UUID | Unset = UNSET,
    principal: str | Unset = UNSET,
    inherited: bool | Unset = UNSET,
    via_groups: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_object_id: str | Unset = UNSET
    if not isinstance(object_id, Unset):
        json_object_id = str(object_id)
    params["object_id"] = json_object_id

    params["principal"] = principal

    params["inherited"] = inherited

    params["via_groups"] = via_groups

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/permissions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PermissionListEnvelope | None:
    if response.status_code == 200:
        response_200 = PermissionListEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | PermissionListEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    object_id: UUID | Unset = UNSET,
    principal: str | Unset = UNSET,
    inherited: bool | Unset = UNSET,
    via_groups: bool | Unset = UNSET,
) -> Response[ErrorResponse | PermissionListEnvelope]:
    """List permissions

     Permissions on objects the caller may read permissions on. object_id narrows them to one object, and
    inherited adds the propagating permissions on every object above it and on the fleet, which can
    decide access to it too: those are listed whenever the caller may read the object's own. principal
    narrows them to one user, service account or group, and via_groups adds, for a user, the permissions
    of each group its identity provider last reported it in while that provider is enabled.

    Args:
        object_id (UUID | Unset):
        principal (str | Unset):
        inherited (bool | Unset):
        via_groups (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PermissionListEnvelope]
    """

    kwargs = _get_kwargs(
        object_id=object_id,
        principal=principal,
        inherited=inherited,
        via_groups=via_groups,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    object_id: UUID | Unset = UNSET,
    principal: str | Unset = UNSET,
    inherited: bool | Unset = UNSET,
    via_groups: bool | Unset = UNSET,
) -> ErrorResponse | PermissionListEnvelope | None:
    """List permissions

     Permissions on objects the caller may read permissions on. object_id narrows them to one object, and
    inherited adds the propagating permissions on every object above it and on the fleet, which can
    decide access to it too: those are listed whenever the caller may read the object's own. principal
    narrows them to one user, service account or group, and via_groups adds, for a user, the permissions
    of each group its identity provider last reported it in while that provider is enabled.

    Args:
        object_id (UUID | Unset):
        principal (str | Unset):
        inherited (bool | Unset):
        via_groups (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PermissionListEnvelope
    """

    return sync_detailed(
        client=client,
        object_id=object_id,
        principal=principal,
        inherited=inherited,
        via_groups=via_groups,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    object_id: UUID | Unset = UNSET,
    principal: str | Unset = UNSET,
    inherited: bool | Unset = UNSET,
    via_groups: bool | Unset = UNSET,
) -> Response[ErrorResponse | PermissionListEnvelope]:
    """List permissions

     Permissions on objects the caller may read permissions on. object_id narrows them to one object, and
    inherited adds the propagating permissions on every object above it and on the fleet, which can
    decide access to it too: those are listed whenever the caller may read the object's own. principal
    narrows them to one user, service account or group, and via_groups adds, for a user, the permissions
    of each group its identity provider last reported it in while that provider is enabled.

    Args:
        object_id (UUID | Unset):
        principal (str | Unset):
        inherited (bool | Unset):
        via_groups (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PermissionListEnvelope]
    """

    kwargs = _get_kwargs(
        object_id=object_id,
        principal=principal,
        inherited=inherited,
        via_groups=via_groups,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    object_id: UUID | Unset = UNSET,
    principal: str | Unset = UNSET,
    inherited: bool | Unset = UNSET,
    via_groups: bool | Unset = UNSET,
) -> ErrorResponse | PermissionListEnvelope | None:
    """List permissions

     Permissions on objects the caller may read permissions on. object_id narrows them to one object, and
    inherited adds the propagating permissions on every object above it and on the fleet, which can
    decide access to it too: those are listed whenever the caller may read the object's own. principal
    narrows them to one user, service account or group, and via_groups adds, for a user, the permissions
    of each group its identity provider last reported it in while that provider is enabled.

    Args:
        object_id (UUID | Unset):
        principal (str | Unset):
        inherited (bool | Unset):
        via_groups (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PermissionListEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            object_id=object_id,
            principal=principal,
            inherited=inherited,
            via_groups=via_groups,
        )
    ).parsed
