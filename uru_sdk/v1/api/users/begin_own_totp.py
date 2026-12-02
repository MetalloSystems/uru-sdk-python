from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.begin_own_totp_body_type_0 import BeginOwnTOTPBodyType0
from ...models.error_response import ErrorResponse
from ...models.factor_change_body import FactorChangeBody
from ...models.totp_enrollment_envelope import TOTPEnrollmentEnvelope
from ...types import Response


def _get_kwargs(
    *,
    body: BeginOwnTOTPBodyType0 | FactorChangeBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/me/mfa/totp",
    }

    if isinstance(body, BeginOwnTOTPBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | TOTPEnrollmentEnvelope | None:
    if response.status_code == 200:
        response_200 = TOTPEnrollmentEnvelope.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | TOTPEnrollmentEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BeginOwnTOTPBodyType0 | FactorChangeBody,
) -> Response[ErrorResponse | TOTPEnrollmentEnvelope]:
    """Start setting up an authenticator app

     Requires current_password and, when the caller already has a second factor, proof of one (a current
    code, a passkey's answer to a challenge or an unused recovery code, each used up), so a session and
    a password alone cannot replace it: without one, 422. Answers a new secret and its QR code for the
    caller's authenticator app, which `PUT /users/me/mfa/totp` confirms with a code. An authenticator
    already in use keeps working until then. Only a local user has one: an identity provider's user
    answers 409. Without an encryption key configured, 422. A request made with an API token answers
    403: sign in to change how you sign in.

    Args:
        body (BeginOwnTOTPBodyType0 | FactorChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TOTPEnrollmentEnvelope]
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
    body: BeginOwnTOTPBodyType0 | FactorChangeBody,
) -> ErrorResponse | TOTPEnrollmentEnvelope | None:
    """Start setting up an authenticator app

     Requires current_password and, when the caller already has a second factor, proof of one (a current
    code, a passkey's answer to a challenge or an unused recovery code, each used up), so a session and
    a password alone cannot replace it: without one, 422. Answers a new secret and its QR code for the
    caller's authenticator app, which `PUT /users/me/mfa/totp` confirms with a code. An authenticator
    already in use keeps working until then. Only a local user has one: an identity provider's user
    answers 409. Without an encryption key configured, 422. A request made with an API token answers
    403: sign in to change how you sign in.

    Args:
        body (BeginOwnTOTPBodyType0 | FactorChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TOTPEnrollmentEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BeginOwnTOTPBodyType0 | FactorChangeBody,
) -> Response[ErrorResponse | TOTPEnrollmentEnvelope]:
    """Start setting up an authenticator app

     Requires current_password and, when the caller already has a second factor, proof of one (a current
    code, a passkey's answer to a challenge or an unused recovery code, each used up), so a session and
    a password alone cannot replace it: without one, 422. Answers a new secret and its QR code for the
    caller's authenticator app, which `PUT /users/me/mfa/totp` confirms with a code. An authenticator
    already in use keeps working until then. Only a local user has one: an identity provider's user
    answers 409. Without an encryption key configured, 422. A request made with an API token answers
    403: sign in to change how you sign in.

    Args:
        body (BeginOwnTOTPBodyType0 | FactorChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TOTPEnrollmentEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BeginOwnTOTPBodyType0 | FactorChangeBody,
) -> ErrorResponse | TOTPEnrollmentEnvelope | None:
    """Start setting up an authenticator app

     Requires current_password and, when the caller already has a second factor, proof of one (a current
    code, a passkey's answer to a challenge or an unused recovery code, each used up), so a session and
    a password alone cannot replace it: without one, 422. Answers a new secret and its QR code for the
    caller's authenticator app, which `PUT /users/me/mfa/totp` confirms with a code. An authenticator
    already in use keeps working until then. Only a local user has one: an identity provider's user
    answers 409. Without an encryption key configured, 422. A request made with an API token answers
    403: sign in to change how you sign in.

    Args:
        body (BeginOwnTOTPBodyType0 | FactorChangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TOTPEnrollmentEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
