from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ai_client_record_list_envelope import AIClientRecordListEnvelope
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ai-clients",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AIClientRecordListEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AIClientRecordListEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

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
) -> Response[AIClientRecordListEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[AIClientRecordListEnvelope | ErrorResponse]:
    """List AI clients

     Lists the AI tools connected to Uru over MCP that you may manage, each with what it may do, when its
    last call went through and whether it is paused: with user.manage on the fleet, each person's
    connection of a client, ordered by the person's email, then, with service_account.manage on the
    fleet, each service account's MCP token, oldest account first. Either privilege opens the list, and
    403 answers a caller with neither.

    Args:
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AIClientRecordListEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> AIClientRecordListEnvelope | ErrorResponse | None:
    """List AI clients

     Lists the AI tools connected to Uru over MCP that you may manage, each with what it may do, when its
    last call went through and whether it is paused: with user.manage on the fleet, each person's
    connection of a client, ordered by the person's email, then, with service_account.manage on the
    fleet, each service account's MCP token, oldest account first. Either privilege opens the list, and
    403 answers a caller with neither.

    Args:
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AIClientRecordListEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[AIClientRecordListEnvelope | ErrorResponse]:
    """List AI clients

     Lists the AI tools connected to Uru over MCP that you may manage, each with what it may do, when its
    last call went through and whether it is paused: with user.manage on the fleet, each person's
    connection of a client, ordered by the person's email, then, with service_account.manage on the
    fleet, each service account's MCP token, oldest account first. Either privilege opens the list, and
    403 answers a caller with neither.

    Args:
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AIClientRecordListEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> AIClientRecordListEnvelope | ErrorResponse | None:
    """List AI clients

     Lists the AI tools connected to Uru over MCP that you may manage, each with what it may do, when its
    last call went through and whether it is paused: with user.manage on the fleet, each person's
    connection of a client, ordered by the person's email, then, with service_account.manage on the
    fleet, each service account's MCP token, oldest account first. Either privilege opens the list, and
    403 answers a caller with neither.

    Args:
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AIClientRecordListEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            offset=offset,
        )
    ).parsed
