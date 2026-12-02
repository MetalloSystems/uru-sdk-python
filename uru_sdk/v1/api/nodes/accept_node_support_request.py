from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.accept_node_support_request_body_type_0 import AcceptNodeSupportRequestBodyType0
from ...models.error_response import ErrorResponse
from ...models.node_support_envelope import NodeSupportEnvelope
from ...models.support_accept_request import SupportAcceptRequest
from ...types import Response


def _get_kwargs(
    id: UUID,
    rid: UUID,
    *,
    body: AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nodes/{id}/support/requests/{rid}/accept".format(
            id=quote(str(id), safe=""),
            rid=quote(str(rid), safe=""),
        ),
    }

    if isinstance(body, AcceptNodeSupportRequestBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | NodeSupportEnvelope | None:
    if response.status_code == 200:
        response_200 = NodeSupportEnvelope.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | NodeSupportEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    rid: UUID,
    *,
    client: AuthenticatedClient,
    body: AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest,
) -> Response[ErrorResponse | NodeSupportEnvelope]:
    """Accept a Metallo engineer's request

    Args:
        id (UUID):
        rid (UUID):
        body (AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | NodeSupportEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        rid=rid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    rid: UUID,
    *,
    client: AuthenticatedClient,
    body: AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest,
) -> ErrorResponse | NodeSupportEnvelope | None:
    """Accept a Metallo engineer's request

    Args:
        id (UUID):
        rid (UUID):
        body (AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | NodeSupportEnvelope
    """

    return sync_detailed(
        id=id,
        rid=rid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    rid: UUID,
    *,
    client: AuthenticatedClient,
    body: AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest,
) -> Response[ErrorResponse | NodeSupportEnvelope]:
    """Accept a Metallo engineer's request

    Args:
        id (UUID):
        rid (UUID):
        body (AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | NodeSupportEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        rid=rid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    rid: UUID,
    *,
    client: AuthenticatedClient,
    body: AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest,
) -> ErrorResponse | NodeSupportEnvelope | None:
    """Accept a Metallo engineer's request

    Args:
        id (UUID):
        rid (UUID):
        body (AcceptNodeSupportRequestBodyType0 | SupportAcceptRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | NodeSupportEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            rid=rid,
            client=client,
            body=body,
        )
    ).parsed
