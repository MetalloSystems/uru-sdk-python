from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_own_passkey_body_type_0 import AddOwnPasskeyBodyType0
from ...models.add_passkey_body import AddPasskeyBody
from ...models.error_response import ErrorResponse
from ...models.passkey_added_envelope import PasskeyAddedEnvelope
from ...types import Response


def _get_kwargs(
    *,
    body: AddOwnPasskeyBodyType0 | AddPasskeyBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/me/mfa/passkeys",
    }

    if isinstance(body, AddOwnPasskeyBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PasskeyAddedEnvelope | None:
    if response.status_code == 200:
        response_200 = PasskeyAddedEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | PasskeyAddedEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AddOwnPasskeyBodyType0 | AddPasskeyBody,
) -> Response[ErrorResponse | PasskeyAddedEnvelope]:
    """Add a passkey

     Takes the browser's answer to the options `POST /users/me/mfa/passkeys/options` gave, once. From
    then on, signing in can ask for the passkey after the password. The caller's first second factor
    also answers 10 one-time recovery codes, shown only now, and ends the refresh tokens of the caller's
    sessions. An answer that does not verify answers 422. 409 when nothing is being added under that
    answer's challenge, when the key is already set up, or when the registration was begun with the
    password alone and the caller has since set up a second factor. A request made with an API token
    answers 403: sign in to change how you sign in.

    Args:
        body (AddOwnPasskeyBodyType0 | AddPasskeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PasskeyAddedEnvelope]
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
    body: AddOwnPasskeyBodyType0 | AddPasskeyBody,
) -> ErrorResponse | PasskeyAddedEnvelope | None:
    """Add a passkey

     Takes the browser's answer to the options `POST /users/me/mfa/passkeys/options` gave, once. From
    then on, signing in can ask for the passkey after the password. The caller's first second factor
    also answers 10 one-time recovery codes, shown only now, and ends the refresh tokens of the caller's
    sessions. An answer that does not verify answers 422. 409 when nothing is being added under that
    answer's challenge, when the key is already set up, or when the registration was begun with the
    password alone and the caller has since set up a second factor. A request made with an API token
    answers 403: sign in to change how you sign in.

    Args:
        body (AddOwnPasskeyBodyType0 | AddPasskeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PasskeyAddedEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AddOwnPasskeyBodyType0 | AddPasskeyBody,
) -> Response[ErrorResponse | PasskeyAddedEnvelope]:
    """Add a passkey

     Takes the browser's answer to the options `POST /users/me/mfa/passkeys/options` gave, once. From
    then on, signing in can ask for the passkey after the password. The caller's first second factor
    also answers 10 one-time recovery codes, shown only now, and ends the refresh tokens of the caller's
    sessions. An answer that does not verify answers 422. 409 when nothing is being added under that
    answer's challenge, when the key is already set up, or when the registration was begun with the
    password alone and the caller has since set up a second factor. A request made with an API token
    answers 403: sign in to change how you sign in.

    Args:
        body (AddOwnPasskeyBodyType0 | AddPasskeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PasskeyAddedEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: AddOwnPasskeyBodyType0 | AddPasskeyBody,
) -> ErrorResponse | PasskeyAddedEnvelope | None:
    """Add a passkey

     Takes the browser's answer to the options `POST /users/me/mfa/passkeys/options` gave, once. From
    then on, signing in can ask for the passkey after the password. The caller's first second factor
    also answers 10 one-time recovery codes, shown only now, and ends the refresh tokens of the caller's
    sessions. An answer that does not verify answers 422. 409 when nothing is being added under that
    answer's challenge, when the key is already set up, or when the registration was begun with the
    password alone and the caller has since set up a second factor. A request made with an API token
    answers 403: sign in to change how you sign in.

    Args:
        body (AddOwnPasskeyBodyType0 | AddPasskeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PasskeyAddedEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
