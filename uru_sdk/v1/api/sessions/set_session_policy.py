from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.session_policy import SessionPolicy
from ...models.session_policy_envelope import SessionPolicyEnvelope
from ...models.set_session_policy_body_type_0 import SetSessionPolicyBodyType0
from ...types import Response


def _get_kwargs(
    *,
    body: SessionPolicy | SetSessionPolicyBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/users/session-policy",
    }

    if isinstance(body, SetSessionPolicyBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SessionPolicyEnvelope | None:
    if response.status_code == 200:
        response_200 = SessionPolicyEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | SessionPolicyEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SessionPolicy | SetSessionPolicyBodyType0,
) -> Response[ErrorResponse | SessionPolicyEnvelope]:
    """Set the session policy

     Sets the idle timeout, which ends a browser session its person has not used for that long however
    often the page polls, and the maximum session length, which ends any session, a browser's or an AI
    client's, that long after it signed in. null turns a limit off, and both are off until set. Sessions
    already open are held to the new policy from their next request. API tokens and service account keys
    are not sessions and are never ended by it. Recorded in the audit log.

    Args:
        body (SessionPolicy | SetSessionPolicyBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SessionPolicyEnvelope]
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
    body: SessionPolicy | SetSessionPolicyBodyType0,
) -> ErrorResponse | SessionPolicyEnvelope | None:
    """Set the session policy

     Sets the idle timeout, which ends a browser session its person has not used for that long however
    often the page polls, and the maximum session length, which ends any session, a browser's or an AI
    client's, that long after it signed in. null turns a limit off, and both are off until set. Sessions
    already open are held to the new policy from their next request. API tokens and service account keys
    are not sessions and are never ended by it. Recorded in the audit log.

    Args:
        body (SessionPolicy | SetSessionPolicyBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SessionPolicyEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SessionPolicy | SetSessionPolicyBodyType0,
) -> Response[ErrorResponse | SessionPolicyEnvelope]:
    """Set the session policy

     Sets the idle timeout, which ends a browser session its person has not used for that long however
    often the page polls, and the maximum session length, which ends any session, a browser's or an AI
    client's, that long after it signed in. null turns a limit off, and both are off until set. Sessions
    already open are held to the new policy from their next request. API tokens and service account keys
    are not sessions and are never ended by it. Recorded in the audit log.

    Args:
        body (SessionPolicy | SetSessionPolicyBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SessionPolicyEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SessionPolicy | SetSessionPolicyBodyType0,
) -> ErrorResponse | SessionPolicyEnvelope | None:
    """Set the session policy

     Sets the idle timeout, which ends a browser session its person has not used for that long however
    often the page polls, and the maximum session length, which ends any session, a browser's or an AI
    client's, that long after it signed in. null turns a limit off, and both are off until set. Sessions
    already open are held to the new policy from their next request. API tokens and service account keys
    are not sessions and are never ended by it. Recorded in the audit log.

    Args:
        body (SessionPolicy | SetSessionPolicyBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SessionPolicyEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
