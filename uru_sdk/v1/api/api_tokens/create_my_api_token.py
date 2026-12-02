from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_token_created_envelope import APITokenCreatedEnvelope
from ...models.create_api_token_request import CreateAPITokenRequest
from ...models.create_my_api_token_body_type_0 import CreateMyAPITokenBodyType0
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: CreateAPITokenRequest | CreateMyAPITokenBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/me/api-tokens",
    }

    if isinstance(body, CreateMyAPITokenBodyType0):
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
    *,
    client: AuthenticatedClient,
    body: CreateAPITokenRequest | CreateMyAPITokenBodyType0,
) -> Response[APITokenCreatedEnvelope | ErrorResponse]:
    """Create a personal API token

     The token is in the response's token and is shown only once: control keeps only its hash. Send it as
    `Authorization: Bearer <token>` to act as yourself on this API, with exactly the access your own
    permissions and your groups' give you at the time of each call. Your groups are the ones your
    identity provider reported when you last signed in or your session renewed. expires_at is required
    and at most 366 days away (422 otherwise). Signing out or changing your password does not end a
    token: revoke it. Only a person has tokens, and a request made with a token cannot create another,
    change anyone's password or second factor, issue a set-password link, mint a service account's
    credentials or create or change an identity provider (403). A token is refused on MCP and in a
    console link. A token is not a sign-in, so an identity provider is never asked about it: a person
    removed or disabled only in their provider keeps their tokens until each expires or is revoked,
    unless the provider provisions over SCIM: its deactivating them deletes their tokens. While their
    provider is off or being removed, or provisions over SCIM and has not provisioned them, their tokens
    are refused, and deleting the provider deletes them.

    Args:
        body (CreateAPITokenRequest | CreateMyAPITokenBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APITokenCreatedEnvelope | ErrorResponse]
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
    body: CreateAPITokenRequest | CreateMyAPITokenBodyType0,
) -> APITokenCreatedEnvelope | ErrorResponse | None:
    """Create a personal API token

     The token is in the response's token and is shown only once: control keeps only its hash. Send it as
    `Authorization: Bearer <token>` to act as yourself on this API, with exactly the access your own
    permissions and your groups' give you at the time of each call. Your groups are the ones your
    identity provider reported when you last signed in or your session renewed. expires_at is required
    and at most 366 days away (422 otherwise). Signing out or changing your password does not end a
    token: revoke it. Only a person has tokens, and a request made with a token cannot create another,
    change anyone's password or second factor, issue a set-password link, mint a service account's
    credentials or create or change an identity provider (403). A token is refused on MCP and in a
    console link. A token is not a sign-in, so an identity provider is never asked about it: a person
    removed or disabled only in their provider keeps their tokens until each expires or is revoked,
    unless the provider provisions over SCIM: its deactivating them deletes their tokens. While their
    provider is off or being removed, or provisions over SCIM and has not provisioned them, their tokens
    are refused, and deleting the provider deletes them.

    Args:
        body (CreateAPITokenRequest | CreateMyAPITokenBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APITokenCreatedEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateAPITokenRequest | CreateMyAPITokenBodyType0,
) -> Response[APITokenCreatedEnvelope | ErrorResponse]:
    """Create a personal API token

     The token is in the response's token and is shown only once: control keeps only its hash. Send it as
    `Authorization: Bearer <token>` to act as yourself on this API, with exactly the access your own
    permissions and your groups' give you at the time of each call. Your groups are the ones your
    identity provider reported when you last signed in or your session renewed. expires_at is required
    and at most 366 days away (422 otherwise). Signing out or changing your password does not end a
    token: revoke it. Only a person has tokens, and a request made with a token cannot create another,
    change anyone's password or second factor, issue a set-password link, mint a service account's
    credentials or create or change an identity provider (403). A token is refused on MCP and in a
    console link. A token is not a sign-in, so an identity provider is never asked about it: a person
    removed or disabled only in their provider keeps their tokens until each expires or is revoked,
    unless the provider provisions over SCIM: its deactivating them deletes their tokens. While their
    provider is off or being removed, or provisions over SCIM and has not provisioned them, their tokens
    are refused, and deleting the provider deletes them.

    Args:
        body (CreateAPITokenRequest | CreateMyAPITokenBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APITokenCreatedEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateAPITokenRequest | CreateMyAPITokenBodyType0,
) -> APITokenCreatedEnvelope | ErrorResponse | None:
    """Create a personal API token

     The token is in the response's token and is shown only once: control keeps only its hash. Send it as
    `Authorization: Bearer <token>` to act as yourself on this API, with exactly the access your own
    permissions and your groups' give you at the time of each call. Your groups are the ones your
    identity provider reported when you last signed in or your session renewed. expires_at is required
    and at most 366 days away (422 otherwise). Signing out or changing your password does not end a
    token: revoke it. Only a person has tokens, and a request made with a token cannot create another,
    change anyone's password or second factor, issue a set-password link, mint a service account's
    credentials or create or change an identity provider (403). A token is refused on MCP and in a
    console link. A token is not a sign-in, so an identity provider is never asked about it: a person
    removed or disabled only in their provider keeps their tokens until each expires or is revoked,
    unless the provider provisions over SCIM: its deactivating them deletes their tokens. While their
    provider is off or being removed, or provisions over SCIM and has not provisioned them, their tokens
    are refused, and deleting the provider deletes them.

    Args:
        body (CreateAPITokenRequest | CreateMyAPITokenBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APITokenCreatedEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
