from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.current_session_envelope import CurrentSessionEnvelope
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/me/sessions/current",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CurrentSessionEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CurrentSessionEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CurrentSessionEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[CurrentSessionEnvelope | ErrorResponse]:
    """Get my current session

     The session this request was made with, and when it ends: idle_ends_at unless its browser reports
    activity first, ends_at however active it is. idle_timeout_seconds is the idle timeout it is held
    to. Each is null when that limit is off, and the idle ones for an AI client, which no idle timeout
    applies to. A request made with an API token has no session and answers 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CurrentSessionEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> CurrentSessionEnvelope | ErrorResponse | None:
    """Get my current session

     The session this request was made with, and when it ends: idle_ends_at unless its browser reports
    activity first, ends_at however active it is. idle_timeout_seconds is the idle timeout it is held
    to. Each is null when that limit is off, and the idle ones for an AI client, which no idle timeout
    applies to. A request made with an API token has no session and answers 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CurrentSessionEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[CurrentSessionEnvelope | ErrorResponse]:
    """Get my current session

     The session this request was made with, and when it ends: idle_ends_at unless its browser reports
    activity first, ends_at however active it is. idle_timeout_seconds is the idle timeout it is held
    to. Each is null when that limit is off, and the idle ones for an AI client, which no idle timeout
    applies to. A request made with an API token has no session and answers 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CurrentSessionEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> CurrentSessionEnvelope | ErrorResponse | None:
    """Get my current session

     The session this request was made with, and when it ends: idle_ends_at unless its browser reports
    activity first, ends_at however active it is. idle_timeout_seconds is the idle timeout it is held
    to. Each is null when that limit is off, and the idle ones for an AI client, which no idle timeout
    applies to. A request made with an API token has no session and answers 404.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CurrentSessionEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
