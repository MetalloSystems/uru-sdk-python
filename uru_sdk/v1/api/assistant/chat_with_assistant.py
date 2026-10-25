from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_chat_request import AgentChatRequest
from ...models.chat_response_envelope import ChatResponseEnvelope
from ...models.chat_with_assistant_body_type_0 import ChatWithAssistantBodyType0
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: AgentChatRequest | ChatWithAssistantBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/agent/chat",
    }

    if isinstance(body, ChatWithAssistantBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChatResponseEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = ChatResponseEnvelope.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 502:
        response_502 = ErrorResponse.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChatResponseEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AgentChatRequest | ChatWithAssistantBodyType0,
) -> Response[ChatResponseEnvelope | ErrorResponse]:
    """Chat with the assistant

     One turn with the assistant, which can read and change only what the caller may, under the caller's
    own privileges. A turn can take up to five minutes. Needs the ai-agent license feature (402 without
    it) and a configured AI gateway (503 without one). The assistant's answer is in reply, and tasks
    lists the background tasks it started, to follow with GET /tasks/{id}. A failure of the AI provider
    answers 502.

    Args:
        body (AgentChatRequest | ChatWithAssistantBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChatResponseEnvelope | ErrorResponse]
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
    body: AgentChatRequest | ChatWithAssistantBodyType0,
) -> ChatResponseEnvelope | ErrorResponse | None:
    """Chat with the assistant

     One turn with the assistant, which can read and change only what the caller may, under the caller's
    own privileges. A turn can take up to five minutes. Needs the ai-agent license feature (402 without
    it) and a configured AI gateway (503 without one). The assistant's answer is in reply, and tasks
    lists the background tasks it started, to follow with GET /tasks/{id}. A failure of the AI provider
    answers 502.

    Args:
        body (AgentChatRequest | ChatWithAssistantBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChatResponseEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AgentChatRequest | ChatWithAssistantBodyType0,
) -> Response[ChatResponseEnvelope | ErrorResponse]:
    """Chat with the assistant

     One turn with the assistant, which can read and change only what the caller may, under the caller's
    own privileges. A turn can take up to five minutes. Needs the ai-agent license feature (402 without
    it) and a configured AI gateway (503 without one). The assistant's answer is in reply, and tasks
    lists the background tasks it started, to follow with GET /tasks/{id}. A failure of the AI provider
    answers 502.

    Args:
        body (AgentChatRequest | ChatWithAssistantBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChatResponseEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: AgentChatRequest | ChatWithAssistantBodyType0,
) -> ChatResponseEnvelope | ErrorResponse | None:
    """Chat with the assistant

     One turn with the assistant, which can read and change only what the caller may, under the caller's
    own privileges. A turn can take up to five minutes. Needs the ai-agent license feature (402 without
    it) and a configured AI gateway (503 without one). The assistant's answer is in reply, and tasks
    lists the background tasks it started, to follow with GET /tasks/{id}. A failure of the AI provider
    answers 502.

    Args:
        body (AgentChatRequest | ChatWithAssistantBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChatResponseEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
