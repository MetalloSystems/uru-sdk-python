from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_token_created_envelope import APITokenCreatedEnvelope
from ...models.create_service_account_api_key_body_type_0 import CreateServiceAccountAPIKeyBodyType0
from ...models.create_service_account_api_key_request import CreateServiceAccountAPIKeyRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/service-accounts/{id}/api-keys".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, CreateServiceAccountAPIKeyBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APITokenCreatedEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = APITokenCreatedEnvelope.from_dict(response.json())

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
) -> Response[APITokenCreatedEnvelope | ErrorResponse]:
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
    body: CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest,
) -> Response[APITokenCreatedEnvelope | ErrorResponse]:
    """Create a service account API key

     The key is in the response's token and is shown only once: control keeps only its hash. Send it as
    `Authorization: Bearer <token>` to act as the service account on this API, with exactly the access
    the account's permissions give it at the time of each call. Without expires_at the key never
    expires, and an expires_at must be in the future (422 otherwise). A request made with an API token
    or key answers 403: sign in to do it. A key is refused on MCP and in a console link. Deleting the
    service account stops its keys.

    Args:
        id (UUID):
        body (CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APITokenCreatedEnvelope | ErrorResponse]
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
    body: CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest,
) -> APITokenCreatedEnvelope | ErrorResponse | None:
    """Create a service account API key

     The key is in the response's token and is shown only once: control keeps only its hash. Send it as
    `Authorization: Bearer <token>` to act as the service account on this API, with exactly the access
    the account's permissions give it at the time of each call. Without expires_at the key never
    expires, and an expires_at must be in the future (422 otherwise). A request made with an API token
    or key answers 403: sign in to do it. A key is refused on MCP and in a console link. Deleting the
    service account stops its keys.

    Args:
        id (UUID):
        body (CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APITokenCreatedEnvelope | ErrorResponse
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
    body: CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest,
) -> Response[APITokenCreatedEnvelope | ErrorResponse]:
    """Create a service account API key

     The key is in the response's token and is shown only once: control keeps only its hash. Send it as
    `Authorization: Bearer <token>` to act as the service account on this API, with exactly the access
    the account's permissions give it at the time of each call. Without expires_at the key never
    expires, and an expires_at must be in the future (422 otherwise). A request made with an API token
    or key answers 403: sign in to do it. A key is refused on MCP and in a console link. Deleting the
    service account stops its keys.

    Args:
        id (UUID):
        body (CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APITokenCreatedEnvelope | ErrorResponse]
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
    body: CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest,
) -> APITokenCreatedEnvelope | ErrorResponse | None:
    """Create a service account API key

     The key is in the response's token and is shown only once: control keeps only its hash. Send it as
    `Authorization: Bearer <token>` to act as the service account on this API, with exactly the access
    the account's permissions give it at the time of each call. Without expires_at the key never
    expires, and an expires_at must be in the future (422 otherwise). A request made with an API token
    or key answers 403: sign in to do it. A key is refused on MCP and in a console link. Deleting the
    service account stops its keys.

    Args:
        id (UUID):
        body (CreateServiceAccountAPIKeyBodyType0 | CreateServiceAccountAPIKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APITokenCreatedEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
