from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ai_client_record_envelope import AIClientRecordEnvelope
from ...models.error_response import ErrorResponse
from ...models.set_ai_capabilities_request import SetAICapabilitiesRequest
from ...models.set_ai_client_capabilities_body_type_0 import SetAIClientCapabilitiesBodyType0
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/ai-clients/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, SetAIClientCapabilitiesBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AIClientRecordEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AIClientRecordEnvelope.from_dict(response.json())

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
) -> Response[AIClientRecordEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0,
) -> Response[AIClientRecordEnvelope | ErrorResponse]:
    """Change what any AI client may do

     Replaces what an AI client may do. Read is always allowed. The change applies to the client's next
    call, with no reconnect, and a client never gets more than its person's or service account's roles
    allow. A person's client needs user.manage on the fleet, and a service account's MCP token
    service_account.manage. A client cannot call this route itself.

    Args:
        id (str):
        body (SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AIClientRecordEnvelope | ErrorResponse]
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
    id: str,
    *,
    client: AuthenticatedClient,
    body: SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0,
) -> AIClientRecordEnvelope | ErrorResponse | None:
    """Change what any AI client may do

     Replaces what an AI client may do. Read is always allowed. The change applies to the client's next
    call, with no reconnect, and a client never gets more than its person's or service account's roles
    allow. A person's client needs user.manage on the fleet, and a service account's MCP token
    service_account.manage. A client cannot call this route itself.

    Args:
        id (str):
        body (SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AIClientRecordEnvelope | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0,
) -> Response[AIClientRecordEnvelope | ErrorResponse]:
    """Change what any AI client may do

     Replaces what an AI client may do. Read is always allowed. The change applies to the client's next
    call, with no reconnect, and a client never gets more than its person's or service account's roles
    allow. A person's client needs user.manage on the fleet, and a service account's MCP token
    service_account.manage. A client cannot call this route itself.

    Args:
        id (str):
        body (SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AIClientRecordEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0,
) -> AIClientRecordEnvelope | ErrorResponse | None:
    """Change what any AI client may do

     Replaces what an AI client may do. Read is always allowed. The change applies to the client's next
    call, with no reconnect, and a client never gets more than its person's or service account's roles
    allow. A person's client needs user.manage on the fleet, and a service account's MCP token
    service_account.manage. A client cannot call this route itself.

    Args:
        id (str):
        body (SetAICapabilitiesRequest | SetAIClientCapabilitiesBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AIClientRecordEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
