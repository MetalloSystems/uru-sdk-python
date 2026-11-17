from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.effective_access_envelope import EffectiveAccessEnvelope
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response


def _get_kwargs(
    *,
    object_id: UUID,
    principal: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_object_id = str(object_id)
    params["object_id"] = json_object_id

    params["principal"] = principal

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/permissions/effective",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EffectiveAccessEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = EffectiveAccessEnvelope.from_dict(response.json())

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
) -> Response[EffectiveAccessEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    object_id: UUID,
    principal: str,
) -> Response[EffectiveAccessEnvelope | ErrorResponse]:
    """Explain a principal's access to an object

     What a user or service account may do on an object and why: the object whose permissions decide (the
    object itself, else the nearest object above it carrying any of the principal's permissions, else
    the fleet), whether its own permissions or its groups' decide there, the roles they give and the
    privileges those come to on the object.

    Args:
        object_id (UUID):
        principal (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EffectiveAccessEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        object_id=object_id,
        principal=principal,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    object_id: UUID,
    principal: str,
) -> EffectiveAccessEnvelope | ErrorResponse | None:
    """Explain a principal's access to an object

     What a user or service account may do on an object and why: the object whose permissions decide (the
    object itself, else the nearest object above it carrying any of the principal's permissions, else
    the fleet), whether its own permissions or its groups' decide there, the roles they give and the
    privileges those come to on the object.

    Args:
        object_id (UUID):
        principal (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EffectiveAccessEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
        object_id=object_id,
        principal=principal,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    object_id: UUID,
    principal: str,
) -> Response[EffectiveAccessEnvelope | ErrorResponse]:
    """Explain a principal's access to an object

     What a user or service account may do on an object and why: the object whose permissions decide (the
    object itself, else the nearest object above it carrying any of the principal's permissions, else
    the fleet), whether its own permissions or its groups' decide there, the roles they give and the
    privileges those come to on the object.

    Args:
        object_id (UUID):
        principal (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EffectiveAccessEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        object_id=object_id,
        principal=principal,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    object_id: UUID,
    principal: str,
) -> EffectiveAccessEnvelope | ErrorResponse | None:
    """Explain a principal's access to an object

     What a user or service account may do on an object and why: the object whose permissions decide (the
    object itself, else the nearest object above it carrying any of the principal's permissions, else
    the fleet), whether its own permissions or its groups' decide there, the roles they give and the
    privileges those come to on the object.

    Args:
        object_id (UUID):
        principal (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EffectiveAccessEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            object_id=object_id,
            principal=principal,
        )
    ).parsed
