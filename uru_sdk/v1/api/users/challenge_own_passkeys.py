from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.passkey_options_envelope import PasskeyOptionsEnvelope
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/me/mfa/passkeys/challenge",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PasskeyOptionsEnvelope | None:
    if response.status_code == 200:
        response_200 = PasskeyOptionsEnvelope.from_dict(response.json())

        return response_200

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

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | PasskeyOptionsEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | PasskeyOptionsEnvelope]:
    """Challenge own passkeys

     Answers the options for navigator.credentials.get over the caller's passkeys. Its answer is the
    passkey proof a factor change takes, once. Several challenges may wait at once, so a new one never
    cancels another. Each spends the caller's attempt budget, as a factor change does. A caller with no
    passkey answers 409, a deployment without an encryption key 422, and one that cannot use passkeys
    503 with the reason. A request made with an API token answers 403: sign in to change how you sign
    in.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PasskeyOptionsEnvelope]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | PasskeyOptionsEnvelope | None:
    """Challenge own passkeys

     Answers the options for navigator.credentials.get over the caller's passkeys. Its answer is the
    passkey proof a factor change takes, once. Several challenges may wait at once, so a new one never
    cancels another. Each spends the caller's attempt budget, as a factor change does. A caller with no
    passkey answers 409, a deployment without an encryption key 422, and one that cannot use passkeys
    503 with the reason. A request made with an API token answers 403: sign in to change how you sign
    in.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PasskeyOptionsEnvelope
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | PasskeyOptionsEnvelope]:
    """Challenge own passkeys

     Answers the options for navigator.credentials.get over the caller's passkeys. Its answer is the
    passkey proof a factor change takes, once. Several challenges may wait at once, so a new one never
    cancels another. Each spends the caller's attempt budget, as a factor change does. A caller with no
    passkey answers 409, a deployment without an encryption key 422, and one that cannot use passkeys
    503 with the reason. A request made with an API token answers 403: sign in to change how you sign
    in.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PasskeyOptionsEnvelope]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | PasskeyOptionsEnvelope | None:
    """Challenge own passkeys

     Answers the options for navigator.credentials.get over the caller's passkeys. Its answer is the
    passkey proof a factor change takes, once. Several challenges may wait at once, so a new one never
    cancels another. Each spends the caller's attempt budget, as a factor change does. A caller with no
    passkey answers 409, a deployment without an encryption key 422, and one that cannot use passkeys
    503 with the reason. A request made with an API token answers 403: sign in to change how you sign
    in.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PasskeyOptionsEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
