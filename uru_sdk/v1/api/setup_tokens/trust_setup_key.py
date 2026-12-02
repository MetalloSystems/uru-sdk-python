from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.setup_key_trust_envelope import SetupKeyTrustEnvelope
from ...models.trust_setup_key_body_type_0 import TrustSetupKeyBodyType0
from ...models.trust_setup_token_body import TrustSetupTokenBody
from ...types import Response


def _get_kwargs(
    *,
    body: TrustSetupKeyBodyType0 | TrustSetupTokenBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/setup-tokens/trust",
    }

    if isinstance(body, TrustSetupKeyBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SetupKeyTrustEnvelope | None:
    if response.status_code == 200:
        response_200 = SetupKeyTrustEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | SetupKeyTrustEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TrustSetupKeyBodyType0 | TrustSetupTokenBody,
) -> Response[ErrorResponse | SetupKeyTrustEnvelope]:
    """Prove control holds a setup key

     Unauthenticated. A node about to enroll names its key by a lookup derived from the key's hash and
    sends a random nonce. Control answers with its CA bundle, the URL nodes reach it at, and an HMAC
    over both and the nonce, keyed by the key's hash, which only a holder of the key can produce. The
    node redeems at that URL, trusting that CA. A lookup naming no usable key answers 401 and spends
    from the redeem's attempt budget, answering 429 when it is empty.

    Args:
        body (TrustSetupKeyBodyType0 | TrustSetupTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SetupKeyTrustEnvelope]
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
    body: TrustSetupKeyBodyType0 | TrustSetupTokenBody,
) -> ErrorResponse | SetupKeyTrustEnvelope | None:
    """Prove control holds a setup key

     Unauthenticated. A node about to enroll names its key by a lookup derived from the key's hash and
    sends a random nonce. Control answers with its CA bundle, the URL nodes reach it at, and an HMAC
    over both and the nonce, keyed by the key's hash, which only a holder of the key can produce. The
    node redeems at that URL, trusting that CA. A lookup naming no usable key answers 401 and spends
    from the redeem's attempt budget, answering 429 when it is empty.

    Args:
        body (TrustSetupKeyBodyType0 | TrustSetupTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SetupKeyTrustEnvelope
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TrustSetupKeyBodyType0 | TrustSetupTokenBody,
) -> Response[ErrorResponse | SetupKeyTrustEnvelope]:
    """Prove control holds a setup key

     Unauthenticated. A node about to enroll names its key by a lookup derived from the key's hash and
    sends a random nonce. Control answers with its CA bundle, the URL nodes reach it at, and an HMAC
    over both and the nonce, keyed by the key's hash, which only a holder of the key can produce. The
    node redeems at that URL, trusting that CA. A lookup naming no usable key answers 401 and spends
    from the redeem's attempt budget, answering 429 when it is empty.

    Args:
        body (TrustSetupKeyBodyType0 | TrustSetupTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SetupKeyTrustEnvelope]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TrustSetupKeyBodyType0 | TrustSetupTokenBody,
) -> ErrorResponse | SetupKeyTrustEnvelope | None:
    """Prove control holds a setup key

     Unauthenticated. A node about to enroll names its key by a lookup derived from the key's hash and
    sends a random nonce. Control answers with its CA bundle, the URL nodes reach it at, and an HMAC
    over both and the nonce, keyed by the key's hash, which only a holder of the key can produce. The
    node redeems at that URL, trusting that CA. A lookup naming no usable key answers 401 and spends
    from the redeem's attempt budget, answering 429 when it is empty.

    Args:
        body (TrustSetupKeyBodyType0 | TrustSetupTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SetupKeyTrustEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
