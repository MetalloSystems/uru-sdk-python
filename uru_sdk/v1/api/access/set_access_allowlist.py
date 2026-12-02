from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.access_allowlist_body import AccessAllowlistBody
from ...models.access_allowlist_envelope import AccessAllowlistEnvelope
from ...models.error_response import ErrorResponse
from ...models.set_access_allowlist_body_type_0 import SetAccessAllowlistBodyType0
from ...types import Response


def _get_kwargs(
    *,
    body: AccessAllowlistBody | SetAccessAllowlistBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/access-allowlist",
    }

    if isinstance(body, SetAccessAllowlistBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccessAllowlistEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AccessAllowlistEnvelope.from_dict(response.json())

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
) -> Response[AccessAllowlistEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AccessAllowlistBody | SetAccessAllowlistBodyType0,
) -> Response[AccessAllowlistEnvelope | ErrorResponse]:
    """Set the access allowlist

     Replaces the list. Any valid list is saved, one that leaves out the caller's own address included,
    which shuts the caller out at its next request. An empty list answers every address. A shell on the
    control plane can clear it again. Each change is audited. Not available to AI clients.

    Args:
        body (AccessAllowlistBody | SetAccessAllowlistBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccessAllowlistEnvelope | ErrorResponse]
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
    body: AccessAllowlistBody | SetAccessAllowlistBodyType0,
) -> AccessAllowlistEnvelope | ErrorResponse | None:
    """Set the access allowlist

     Replaces the list. Any valid list is saved, one that leaves out the caller's own address included,
    which shuts the caller out at its next request. An empty list answers every address. A shell on the
    control plane can clear it again. Each change is audited. Not available to AI clients.

    Args:
        body (AccessAllowlistBody | SetAccessAllowlistBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccessAllowlistEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AccessAllowlistBody | SetAccessAllowlistBodyType0,
) -> Response[AccessAllowlistEnvelope | ErrorResponse]:
    """Set the access allowlist

     Replaces the list. Any valid list is saved, one that leaves out the caller's own address included,
    which shuts the caller out at its next request. An empty list answers every address. A shell on the
    control plane can clear it again. Each change is audited. Not available to AI clients.

    Args:
        body (AccessAllowlistBody | SetAccessAllowlistBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccessAllowlistEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: AccessAllowlistBody | SetAccessAllowlistBodyType0,
) -> AccessAllowlistEnvelope | ErrorResponse | None:
    """Set the access allowlist

     Replaces the list. Any valid list is saved, one that leaves out the caller's own address included,
    which shuts the caller out at its next request. An empty list answers every address. A shell on the
    control plane can clear it again. Each change is audited. Not available to AI clients.

    Args:
        body (AccessAllowlistBody | SetAccessAllowlistBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccessAllowlistEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
