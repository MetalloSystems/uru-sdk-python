from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.setup_status_envelope import SetupStatusEnvelope
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/setup",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SetupStatusEnvelope | None:
    if response.status_code == 200:
        response_200 = SetupStatusEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | SetupStatusEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | SetupStatusEnvelope]:
    """Get first-run setup status

     Unauthenticated. admin_required is true until the deployment's first Fleet Admin exists; the UI
    sends a visitor to the setup wizard while it is. After that, completed is false until the Getting
    Started wizard is finished, and the UI keeps every signed-in user on it until then.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SetupStatusEnvelope]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | SetupStatusEnvelope | None:
    """Get first-run setup status

     Unauthenticated. admin_required is true until the deployment's first Fleet Admin exists; the UI
    sends a visitor to the setup wizard while it is. After that, completed is false until the Getting
    Started wizard is finished, and the UI keeps every signed-in user on it until then.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SetupStatusEnvelope
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | SetupStatusEnvelope]:
    """Get first-run setup status

     Unauthenticated. admin_required is true until the deployment's first Fleet Admin exists; the UI
    sends a visitor to the setup wizard while it is. After that, completed is false until the Getting
    Started wizard is finished, and the UI keeps every signed-in user on it until then.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SetupStatusEnvelope]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | SetupStatusEnvelope | None:
    """Get first-run setup status

     Unauthenticated. admin_required is true until the deployment's first Fleet Admin exists; the UI
    sends a visitor to the setup wizard while it is. After that, completed is false until the Getting
    Started wizard is finished, and the UI keeps every signed-in user on it until then.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SetupStatusEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
