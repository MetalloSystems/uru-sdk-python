from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.factor_change_body import FactorChangeBody
from ...models.remove_own_totp_body_type_0 import RemoveOwnTOTPBodyType0
from ...types import Response


def _get_kwargs(
    *,
    body: FactorChangeBody | RemoveOwnTOTPBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/users/me/mfa/totp",
    }

    if isinstance(body, RemoveOwnTOTPBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | ErrorResponse | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: FactorChangeBody | RemoveOwnTOTPBodyType0,
) -> Response[Any | ErrorResponse]:
    """Remove own authenticator app

     Requires current_password and proof of a current factor (see `DELETE /users/me/mfa`). With a passkey
    left, ends the refresh tokens of the caller's sessions. When it is the caller's last factor, it also
    removes the recovery codes and ends every session, and is refused with 409 while the fleet's policy
    requires a second factor of the caller. A caller with no authenticator app answers 409. A request
    made with an API token answers 403: sign in to change how you sign in.

    Args:
        body (FactorChangeBody | RemoveOwnTOTPBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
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
    body: FactorChangeBody | RemoveOwnTOTPBodyType0,
) -> Any | ErrorResponse | None:
    """Remove own authenticator app

     Requires current_password and proof of a current factor (see `DELETE /users/me/mfa`). With a passkey
    left, ends the refresh tokens of the caller's sessions. When it is the caller's last factor, it also
    removes the recovery codes and ends every session, and is refused with 409 while the fleet's policy
    requires a second factor of the caller. A caller with no authenticator app answers 409. A request
    made with an API token answers 403: sign in to change how you sign in.

    Args:
        body (FactorChangeBody | RemoveOwnTOTPBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: FactorChangeBody | RemoveOwnTOTPBodyType0,
) -> Response[Any | ErrorResponse]:
    """Remove own authenticator app

     Requires current_password and proof of a current factor (see `DELETE /users/me/mfa`). With a passkey
    left, ends the refresh tokens of the caller's sessions. When it is the caller's last factor, it also
    removes the recovery codes and ends every session, and is refused with 409 while the fleet's policy
    requires a second factor of the caller. A caller with no authenticator app answers 409. A request
    made with an API token answers 403: sign in to change how you sign in.

    Args:
        body (FactorChangeBody | RemoveOwnTOTPBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: FactorChangeBody | RemoveOwnTOTPBodyType0,
) -> Any | ErrorResponse | None:
    """Remove own authenticator app

     Requires current_password and proof of a current factor (see `DELETE /users/me/mfa`). With a passkey
    left, ends the refresh tokens of the caller's sessions. When it is the caller's last factor, it also
    removes the recovery codes and ends every session, and is refused with 409 while the fleet's policy
    requires a second factor of the caller. A caller with no authenticator app answers 409. A request
    made with an API token answers 403: sign in to change how you sign in.

    Args:
        body (FactorChangeBody | RemoveOwnTOTPBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
