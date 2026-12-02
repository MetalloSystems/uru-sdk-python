from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ai_client_grant_envelope import AIClientGrantEnvelope
from ...models.error_response import ErrorResponse
from ...models.set_ai_capabilities_request import SetAICapabilitiesRequest
from ...models.set_my_ai_client_capabilities_body_type_0 import SetMyAIClientCapabilitiesBodyType0
from ...types import Response


def _get_kwargs(
    client_id: str,
    *,
    body: SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/me/ai-clients/{client_id}".format(
            client_id=quote(str(client_id), safe=""),
        ),
    }

    if isinstance(body, SetMyAIClientCapabilitiesBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AIClientGrantEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AIClientGrantEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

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
) -> Response[AIClientGrantEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    client_id: str,
    *,
    client: AuthenticatedClient,
    body: SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0,
) -> Response[AIClientGrantEnvelope | ErrorResponse]:
    """Change what an AI client may do

     Replaces what an AI client you connected may do. Read is always allowed. The change applies to the
    client's next call, with no reconnect. A client never gets more than your own roles allow. A client
    cannot call this route itself.

    Args:
        client_id (str):
        body (SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AIClientGrantEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        client_id=client_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    client_id: str,
    *,
    client: AuthenticatedClient,
    body: SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0,
) -> AIClientGrantEnvelope | ErrorResponse | None:
    """Change what an AI client may do

     Replaces what an AI client you connected may do. Read is always allowed. The change applies to the
    client's next call, with no reconnect. A client never gets more than your own roles allow. A client
    cannot call this route itself.

    Args:
        client_id (str):
        body (SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AIClientGrantEnvelope | ErrorResponse
    """

    return sync_detailed(
        client_id=client_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    client_id: str,
    *,
    client: AuthenticatedClient,
    body: SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0,
) -> Response[AIClientGrantEnvelope | ErrorResponse]:
    """Change what an AI client may do

     Replaces what an AI client you connected may do. Read is always allowed. The change applies to the
    client's next call, with no reconnect. A client never gets more than your own roles allow. A client
    cannot call this route itself.

    Args:
        client_id (str):
        body (SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AIClientGrantEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        client_id=client_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    client_id: str,
    *,
    client: AuthenticatedClient,
    body: SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0,
) -> AIClientGrantEnvelope | ErrorResponse | None:
    """Change what an AI client may do

     Replaces what an AI client you connected may do. Read is always allowed. The change applies to the
    client's next call, with no reconnect. A client never gets more than your own roles allow. A client
    cannot call this route itself.

    Args:
        client_id (str):
        body (SetAICapabilitiesRequest | SetMyAIClientCapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AIClientGrantEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client_id=client_id,
            client=client,
            body=body,
        )
    ).parsed
