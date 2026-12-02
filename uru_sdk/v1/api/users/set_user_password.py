import sys
import warnings
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.set_password_body import SetPasswordBody
from ...types import Response


def _caller_level() -> int:
    """The stacklevel, seen from _get_kwargs, of the first frame outside this package."""
    package = __name__.split(".api.")[0]
    frame = sys._getframe(1)
    level = 1
    while frame.f_back is not None and frame.f_globals.get("__name__", "").startswith(package):
        frame = frame.f_back
        level += 1
    return level


def _get_kwargs(
    id: UUID,
    *,
    body: SetPasswordBody,
) -> dict[str, Any]:
    warnings.warn(
        "PUT /users/{id}/password is deprecated and will be removed from the API",
        DeprecationWarning,
        stacklevel=_caller_level(),
    )
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/users/{id}/password".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ErrorResponse | None:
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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ErrorResponse]:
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
    body: SetPasswordBody,
) -> Response[ErrorResponse]:
    """Set user password (refused)

     Deprecated. Always refused (422): nobody but the person chooses their password. Issue them a set-
    password link with POST /users/{id}/password-link, and they choose it there. Your own password is
    changed with PUT /users/me/password, and this route says so when it names your own account. A
    request made with an API token answers 403: sign in to do it.

    Args:
        id (UUID):
        body (SetPasswordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse]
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
    body: SetPasswordBody,
) -> ErrorResponse | None:
    """Set user password (refused)

     Deprecated. Always refused (422): nobody but the person chooses their password. Issue them a set-
    password link with POST /users/{id}/password-link, and they choose it there. Your own password is
    changed with PUT /users/me/password, and this route says so when it names your own account. A
    request made with an API token answers 403: sign in to do it.

    Args:
        id (UUID):
        body (SetPasswordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse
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
    body: SetPasswordBody,
) -> Response[ErrorResponse]:
    """Set user password (refused)

     Deprecated. Always refused (422): nobody but the person chooses their password. Issue them a set-
    password link with POST /users/{id}/password-link, and they choose it there. Your own password is
    changed with PUT /users/me/password, and this route says so when it names your own account. A
    request made with an API token answers 403: sign in to do it.

    Args:
        id (UUID):
        body (SetPasswordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse]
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
    body: SetPasswordBody,
) -> ErrorResponse | None:
    """Set user password (refused)

     Deprecated. Always refused (422): nobody but the person chooses their password. Issue them a set-
    password link with POST /users/{id}/password-link, and they choose it there. Your own password is
    changed with PUT /users/me/password, and this route says so when it names your own account. A
    request made with an API token answers 403: sign in to do it.

    Args:
        id (UUID):
        body (SetPasswordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
