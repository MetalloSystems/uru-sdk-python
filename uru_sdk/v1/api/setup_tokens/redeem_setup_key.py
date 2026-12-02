from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.redeem_setup_key_body_type_0 import RedeemSetupKeyBodyType0
from ...models.redeem_setup_token_body import RedeemSetupTokenBody
from ...models.setup_key_redeemed_envelope import SetupKeyRedeemedEnvelope
from ...types import Response


def _get_kwargs(
    *,
    body: RedeemSetupKeyBodyType0 | RedeemSetupTokenBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/setup-tokens/redeem",
    }

    if isinstance(body, RedeemSetupKeyBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SetupKeyRedeemedEnvelope | None:
    if response.status_code == 200:
        response_200 = SetupKeyRedeemedEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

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
) -> Response[ErrorResponse | SetupKeyRedeemedEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RedeemSetupKeyBodyType0 | RedeemSetupTokenBody,
) -> Response[ErrorResponse | SetupKeyRedeemedEnvelope]:
    """Enroll a node with a setup key

     Unauthenticated: the setup key in the body is the credential, and what a node's console or an
    unattended install sends. Answers what the node needs to join: the addresses of the message bus and
    the network controller and, when csr is sent and the deployment has a certificate authority, the
    signed node certificate and the CA to trust. A control plane that carries nodes over WireGuard
    enrolls only a node that sends csr and wg_public_key, and answers with the node's tunnel. A key that
    cannot enroll the node answers 401. Wrong keys spend from one shared budget, answering 429 when it
    is empty.

    Args:
        body (RedeemSetupKeyBodyType0 | RedeemSetupTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SetupKeyRedeemedEnvelope]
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
    client: AuthenticatedClient | Client,
    body: RedeemSetupKeyBodyType0 | RedeemSetupTokenBody,
) -> ErrorResponse | SetupKeyRedeemedEnvelope | None:
    """Enroll a node with a setup key

     Unauthenticated: the setup key in the body is the credential, and what a node's console or an
    unattended install sends. Answers what the node needs to join: the addresses of the message bus and
    the network controller and, when csr is sent and the deployment has a certificate authority, the
    signed node certificate and the CA to trust. A control plane that carries nodes over WireGuard
    enrolls only a node that sends csr and wg_public_key, and answers with the node's tunnel. A key that
    cannot enroll the node answers 401. Wrong keys spend from one shared budget, answering 429 when it
    is empty.

    Args:
        body (RedeemSetupKeyBodyType0 | RedeemSetupTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SetupKeyRedeemedEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RedeemSetupKeyBodyType0 | RedeemSetupTokenBody,
) -> Response[ErrorResponse | SetupKeyRedeemedEnvelope]:
    """Enroll a node with a setup key

     Unauthenticated: the setup key in the body is the credential, and what a node's console or an
    unattended install sends. Answers what the node needs to join: the addresses of the message bus and
    the network controller and, when csr is sent and the deployment has a certificate authority, the
    signed node certificate and the CA to trust. A control plane that carries nodes over WireGuard
    enrolls only a node that sends csr and wg_public_key, and answers with the node's tunnel. A key that
    cannot enroll the node answers 401. Wrong keys spend from one shared budget, answering 429 when it
    is empty.

    Args:
        body (RedeemSetupKeyBodyType0 | RedeemSetupTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SetupKeyRedeemedEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: RedeemSetupKeyBodyType0 | RedeemSetupTokenBody,
) -> ErrorResponse | SetupKeyRedeemedEnvelope | None:
    """Enroll a node with a setup key

     Unauthenticated: the setup key in the body is the credential, and what a node's console or an
    unattended install sends. Answers what the node needs to join: the addresses of the message bus and
    the network controller and, when csr is sent and the deployment has a certificate authority, the
    signed node certificate and the CA to trust. A control plane that carries nodes over WireGuard
    enrolls only a node that sends csr and wg_public_key, and answers with the node's tunnel. A key that
    cannot enroll the node answers 401. Wrong keys spend from one shared budget, answering 429 when it
    is empty.

    Args:
        body (RedeemSetupKeyBodyType0 | RedeemSetupTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SetupKeyRedeemedEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
