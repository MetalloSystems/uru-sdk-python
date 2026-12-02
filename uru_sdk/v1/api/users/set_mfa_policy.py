from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.mfa_policy_body import MfaPolicyBody
from ...models.mfa_policy_envelope import MFAPolicyEnvelope
from ...models.set_mfa_policy_body_type_0 import SetMFAPolicyBodyType0
from ...types import Response


def _get_kwargs(
    *,
    body: MfaPolicyBody | SetMFAPolicyBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/users/mfa-policy",
    }

    if isinstance(body, SetMFAPolicyBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | MFAPolicyEnvelope | None:
    if response.status_code == 200:
        response_200 = MFAPolicyEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | MFAPolicyEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: MfaPolicyBody | SetMFAPolicyBodyType0,
) -> Response[ErrorResponse | MFAPolicyEnvelope]:
    """Set the second-factor policy

     Users the policy newly covers who have no second factor set one up at their next sign-in, before it
    finishes. Sessions already open are not ended. Identity providers' users are never asked: their
    provider signs them in. Requiring a factor without an encryption key configured answers 422.

    Args:
        body (MfaPolicyBody | SetMFAPolicyBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MFAPolicyEnvelope]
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
    body: MfaPolicyBody | SetMFAPolicyBodyType0,
) -> ErrorResponse | MFAPolicyEnvelope | None:
    """Set the second-factor policy

     Users the policy newly covers who have no second factor set one up at their next sign-in, before it
    finishes. Sessions already open are not ended. Identity providers' users are never asked: their
    provider signs them in. Requiring a factor without an encryption key configured answers 422.

    Args:
        body (MfaPolicyBody | SetMFAPolicyBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MFAPolicyEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: MfaPolicyBody | SetMFAPolicyBodyType0,
) -> Response[ErrorResponse | MFAPolicyEnvelope]:
    """Set the second-factor policy

     Users the policy newly covers who have no second factor set one up at their next sign-in, before it
    finishes. Sessions already open are not ended. Identity providers' users are never asked: their
    provider signs them in. Requiring a factor without an encryption key configured answers 422.

    Args:
        body (MfaPolicyBody | SetMFAPolicyBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MFAPolicyEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: MfaPolicyBody | SetMFAPolicyBodyType0,
) -> ErrorResponse | MFAPolicyEnvelope | None:
    """Set the second-factor policy

     Users the policy newly covers who have no second factor set one up at their next sign-in, before it
    finishes. Sessions already open are not ended. Identity providers' users are never asked: their
    provider signs them in. Requiring a factor without an encryption key configured answers 422.

    Args:
        body (MfaPolicyBody | SetMFAPolicyBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MFAPolicyEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
