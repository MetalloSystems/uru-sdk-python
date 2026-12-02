from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.begin_own_passkey_body_type_0 import BeginOwnPasskeyBodyType0
from ...models.error_response import ErrorResponse
from ...models.factor_change_body import FactorChangeBody
from ...models.passkey_options_envelope import PasskeyOptionsEnvelope
from ...types import Response


def _get_kwargs(
    *,
    body: BeginOwnPasskeyBodyType0 | FactorChangeBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/me/mfa/passkeys/options",
    }

    if isinstance(body, BeginOwnPasskeyBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PasskeyOptionsEnvelope | None:
    if response.status_code == 200:
        response_200 = PasskeyOptionsEnvelope.from_dict(response.json())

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
    body: BeginOwnPasskeyBodyType0 | FactorChangeBody,
) -> Response[ErrorResponse | PasskeyOptionsEnvelope]:
    """Start adding a passkey

     Requires current_password and, when the caller already has a second factor, proof of one (see
    `DELETE /users/me/mfa`): without it, 422. Answers the options for navigator.credentials.create,
    whose answer `POST /users/me/mfa/passkeys` takes. A passkey works only at the address it was added
    at: a deployment whose base URL later changes host loses them. Only a local user has one: an
    identity provider's user answers 409. Without an encryption key, 422. Where browsers cannot use
    passkeys (an IP address, or HTTP other than at localhost), 503 with the reason. A request made with
    an API token answers 403: sign in to change how you sign in.

    Args:
        body (BeginOwnPasskeyBodyType0 | FactorChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PasskeyOptionsEnvelope]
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
    body: BeginOwnPasskeyBodyType0 | FactorChangeBody,
) -> ErrorResponse | PasskeyOptionsEnvelope | None:
    """Start adding a passkey

     Requires current_password and, when the caller already has a second factor, proof of one (see
    `DELETE /users/me/mfa`): without it, 422. Answers the options for navigator.credentials.create,
    whose answer `POST /users/me/mfa/passkeys` takes. A passkey works only at the address it was added
    at: a deployment whose base URL later changes host loses them. Only a local user has one: an
    identity provider's user answers 409. Without an encryption key, 422. Where browsers cannot use
    passkeys (an IP address, or HTTP other than at localhost), 503 with the reason. A request made with
    an API token answers 403: sign in to change how you sign in.

    Args:
        body (BeginOwnPasskeyBodyType0 | FactorChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PasskeyOptionsEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BeginOwnPasskeyBodyType0 | FactorChangeBody,
) -> Response[ErrorResponse | PasskeyOptionsEnvelope]:
    """Start adding a passkey

     Requires current_password and, when the caller already has a second factor, proof of one (see
    `DELETE /users/me/mfa`): without it, 422. Answers the options for navigator.credentials.create,
    whose answer `POST /users/me/mfa/passkeys` takes. A passkey works only at the address it was added
    at: a deployment whose base URL later changes host loses them. Only a local user has one: an
    identity provider's user answers 409. Without an encryption key, 422. Where browsers cannot use
    passkeys (an IP address, or HTTP other than at localhost), 503 with the reason. A request made with
    an API token answers 403: sign in to change how you sign in.

    Args:
        body (BeginOwnPasskeyBodyType0 | FactorChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PasskeyOptionsEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BeginOwnPasskeyBodyType0 | FactorChangeBody,
) -> ErrorResponse | PasskeyOptionsEnvelope | None:
    """Start adding a passkey

     Requires current_password and, when the caller already has a second factor, proof of one (see
    `DELETE /users/me/mfa`): without it, 422. Answers the options for navigator.credentials.create,
    whose answer `POST /users/me/mfa/passkeys` takes. A passkey works only at the address it was added
    at: a deployment whose base URL later changes host loses them. Only a local user has one: an
    identity provider's user answers 409. Without an encryption key, 422. Where browsers cannot use
    passkeys (an IP address, or HTTP other than at localhost), 503 with the reason. A request made with
    an API token answers 403: sign in to change how you sign in.

    Args:
        body (BeginOwnPasskeyBodyType0 | FactorChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PasskeyOptionsEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
