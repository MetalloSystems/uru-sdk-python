from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.scim_token_created_envelope import SCIMTokenCreatedEnvelope
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity-providers/{id}/scim/tokens".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SCIMTokenCreatedEnvelope | None:
    if response.status_code == 200:
        response_200 = SCIMTokenCreatedEnvelope.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | SCIMTokenCreatedEnvelope]:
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
) -> Response[ErrorResponse | SCIMTokenCreatedEnvelope]:
    """Create a provisioning token

     Makes another provisioning token for a provider that provisions, so its token can be replaced
    without a gap: give the provider the new one, then revoke the old. The token is shown only once. A
    provider holds at most two, and a third answers 409, as does a provider not provisioning. A request
    made with an API token answers 403: sign in to do it. Not available to AI clients.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SCIMTokenCreatedEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | SCIMTokenCreatedEnvelope | None:
    """Create a provisioning token

     Makes another provisioning token for a provider that provisions, so its token can be replaced
    without a gap: give the provider the new one, then revoke the old. The token is shown only once. A
    provider holds at most two, and a third answers 409, as does a provider not provisioning. A request
    made with an API token answers 403: sign in to do it. Not available to AI clients.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SCIMTokenCreatedEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | SCIMTokenCreatedEnvelope]:
    """Create a provisioning token

     Makes another provisioning token for a provider that provisions, so its token can be replaced
    without a gap: give the provider the new one, then revoke the old. The token is shown only once. A
    provider holds at most two, and a third answers 409, as does a provider not provisioning. A request
    made with an API token answers 403: sign in to do it. Not available to AI clients.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SCIMTokenCreatedEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | SCIMTokenCreatedEnvelope | None:
    """Create a provisioning token

     Makes another provisioning token for a provider that provisions, so its token can be replaced
    without a gap: give the provider the new one, then revoke the old. The token is shown only once. A
    provider holds at most two, and a third answers 409, as does a provider not provisioning. A request
    made with an API token answers 403: sign in to do it. Not available to AI clients.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SCIMTokenCreatedEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
