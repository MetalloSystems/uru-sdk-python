from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.service_account_envelope import ServiceAccountEnvelope
from ...models.set_ai_capabilities_request import SetAICapabilitiesRequest
from ...models.set_service_account_ai_capabilities_body_type_0 import SetServiceAccountAICapabilitiesBodyType0
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/service-accounts/{id}/ai-capabilities".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, SetServiceAccountAICapabilitiesBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ServiceAccountEnvelope | None:
    if response.status_code == 200:
        response_200 = ServiceAccountEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | ServiceAccountEnvelope]:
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
    body: SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0,
) -> Response[ErrorResponse | ServiceAccountEnvelope]:
    """Change what a service account's AI client may do

     Requires the admin role. Replaces what the account's MCP token may do. Read is always allowed, and a
    new account starts with read only. The change applies to the token's next call. The account's role
    bindings still limit it, and its /api/v1 token is not affected. An AI client cannot call this route.

    Args:
        id (UUID):
        body (SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ServiceAccountEnvelope]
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
    body: SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0,
) -> ErrorResponse | ServiceAccountEnvelope | None:
    """Change what a service account's AI client may do

     Requires the admin role. Replaces what the account's MCP token may do. Read is always allowed, and a
    new account starts with read only. The change applies to the token's next call. The account's role
    bindings still limit it, and its /api/v1 token is not affected. An AI client cannot call this route.

    Args:
        id (UUID):
        body (SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ServiceAccountEnvelope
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
    body: SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0,
) -> Response[ErrorResponse | ServiceAccountEnvelope]:
    """Change what a service account's AI client may do

     Requires the admin role. Replaces what the account's MCP token may do. Read is always allowed, and a
    new account starts with read only. The change applies to the token's next call. The account's role
    bindings still limit it, and its /api/v1 token is not affected. An AI client cannot call this route.

    Args:
        id (UUID):
        body (SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ServiceAccountEnvelope]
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
    body: SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0,
) -> ErrorResponse | ServiceAccountEnvelope | None:
    """Change what a service account's AI client may do

     Requires the admin role. Replaces what the account's MCP token may do. Read is always allowed, and a
    new account starts with read only. The change applies to the token's next call. The account's role
    bindings still limit it, and its /api/v1 token is not affected. An AI client cannot call this route.

    Args:
        id (UUID):
        body (SetAICapabilitiesRequest | SetServiceAccountAICapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ServiceAccountEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
