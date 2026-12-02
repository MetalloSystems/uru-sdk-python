from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_my_privileges_body_type_0 import CheckMyPrivilegesBodyType0
from ...models.error_response import ErrorResponse
from ...models.privilege_answer_list_envelope import PrivilegeAnswerListEnvelope
from ...models.privilege_checks import PrivilegeChecks
from ...types import Response


def _get_kwargs(
    *,
    body: CheckMyPrivilegesBodyType0 | PrivilegeChecks,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/me/privileges",
    }

    if isinstance(body, CheckMyPrivilegesBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PrivilegeAnswerListEnvelope | None:
    if response.status_code == 200:
        response_200 = PrivilegeAnswerListEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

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
) -> Response[ErrorResponse | PrivilegeAnswerListEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CheckMyPrivilegesBodyType0 | PrivilegeChecks,
) -> Response[ErrorResponse | PrivilegeAnswerListEnvelope]:
    """Check my privileges

     Answers, in order, whether the caller holds each privilege on each object, or anywhere at all for a
    question naming no object. An object that does not exist is answered as one directly under the fleet
    would be. It changes nothing, so an AI client with the read capability may call it.

    Args:
        body (CheckMyPrivilegesBodyType0 | PrivilegeChecks):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PrivilegeAnswerListEnvelope]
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
    body: CheckMyPrivilegesBodyType0 | PrivilegeChecks,
) -> ErrorResponse | PrivilegeAnswerListEnvelope | None:
    """Check my privileges

     Answers, in order, whether the caller holds each privilege on each object, or anywhere at all for a
    question naming no object. An object that does not exist is answered as one directly under the fleet
    would be. It changes nothing, so an AI client with the read capability may call it.

    Args:
        body (CheckMyPrivilegesBodyType0 | PrivilegeChecks):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PrivilegeAnswerListEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CheckMyPrivilegesBodyType0 | PrivilegeChecks,
) -> Response[ErrorResponse | PrivilegeAnswerListEnvelope]:
    """Check my privileges

     Answers, in order, whether the caller holds each privilege on each object, or anywhere at all for a
    question naming no object. An object that does not exist is answered as one directly under the fleet
    would be. It changes nothing, so an AI client with the read capability may call it.

    Args:
        body (CheckMyPrivilegesBodyType0 | PrivilegeChecks):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PrivilegeAnswerListEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CheckMyPrivilegesBodyType0 | PrivilegeChecks,
) -> ErrorResponse | PrivilegeAnswerListEnvelope | None:
    """Check my privileges

     Answers, in order, whether the caller holds each privilege on each object, or anywhere at all for a
    question naming no object. An object that does not exist is answered as one directly under the fleet
    would be. It changes nothing, so an AI client with the read capability may call it.

    Args:
        body (CheckMyPrivilegesBodyType0 | PrivilegeChecks):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PrivilegeAnswerListEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
