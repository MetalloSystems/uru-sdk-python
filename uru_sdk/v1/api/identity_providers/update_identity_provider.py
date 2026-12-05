from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.identity_provider_envelope import IdentityProviderEnvelope
from ...models.update_identity_provider_request import UpdateIdentityProviderRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: UpdateIdentityProviderRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/identity-providers/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | IdentityProviderEnvelope | None:
    if response.status_code == 200:
        response_200 = IdentityProviderEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | IdentityProviderEnvelope]:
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
    body: UpdateIdentityProviderRequest,
) -> Response[ErrorResponse | IdentityProviderEnvelope]:
    """Update identity provider

     Requires the admin role. provider_type cannot be changed. An empty client_secret keeps the currently
    stored one, unless config.issuer, config.host, config.security, config.insecure_skip_verify or
    config.ca_cert changes, which needs it again (422 without). A request made with an API token answers
    403: sign in to do it.

    Args:
        id (UUID):
        body (UpdateIdentityProviderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | IdentityProviderEnvelope]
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
    body: UpdateIdentityProviderRequest,
) -> ErrorResponse | IdentityProviderEnvelope | None:
    """Update identity provider

     Requires the admin role. provider_type cannot be changed. An empty client_secret keeps the currently
    stored one, unless config.issuer, config.host, config.security, config.insecure_skip_verify or
    config.ca_cert changes, which needs it again (422 without). A request made with an API token answers
    403: sign in to do it.

    Args:
        id (UUID):
        body (UpdateIdentityProviderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | IdentityProviderEnvelope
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
    body: UpdateIdentityProviderRequest,
) -> Response[ErrorResponse | IdentityProviderEnvelope]:
    """Update identity provider

     Requires the admin role. provider_type cannot be changed. An empty client_secret keeps the currently
    stored one, unless config.issuer, config.host, config.security, config.insecure_skip_verify or
    config.ca_cert changes, which needs it again (422 without). A request made with an API token answers
    403: sign in to do it.

    Args:
        id (UUID):
        body (UpdateIdentityProviderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | IdentityProviderEnvelope]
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
    body: UpdateIdentityProviderRequest,
) -> ErrorResponse | IdentityProviderEnvelope | None:
    """Update identity provider

     Requires the admin role. provider_type cannot be changed. An empty client_secret keeps the currently
    stored one, unless config.issuer, config.host, config.security, config.insecure_skip_verify or
    config.ca_cert changes, which needs it again (422 without). A request made with an API token answers
    403: sign in to do it.

    Args:
        id (UUID):
        body (UpdateIdentityProviderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | IdentityProviderEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
