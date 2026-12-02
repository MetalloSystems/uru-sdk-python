from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.answer_file_envelope import AnswerFileEnvelope
from ...models.answer_file_request import AnswerFileRequest
from ...models.create_install_answer_file_body_type_0 import CreateInstallAnswerFileBodyType0
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: AnswerFileRequest | CreateInstallAnswerFileBodyType0,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/install-media/answer-file",
    }

    if isinstance(body, CreateInstallAnswerFileBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AnswerFileEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AnswerFileEnvelope.from_dict(response.json())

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
) -> Response[AnswerFileEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AnswerFileRequest | CreateInstallAnswerFileBodyType0,
) -> Response[AnswerFileEnvelope | ErrorResponse]:
    """Build an install answer file

     Builds the answer file (uru-install.json) an unattended install reads. answers is the file without
    its secrets: root_password is hashed by control, and setup_key mints the setup key
    answers.enrollment carries, so it leaves that out. The servers join setup_key.cluster_id, as with a
    setup key made on its own, and minting it needs setup_token.manage on that cluster. The file is
    checked as the installer checks it, and a file that fails is a 422.

    Args:
        body (AnswerFileRequest | CreateInstallAnswerFileBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnswerFileEnvelope | ErrorResponse]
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
    body: AnswerFileRequest | CreateInstallAnswerFileBodyType0,
) -> AnswerFileEnvelope | ErrorResponse | None:
    """Build an install answer file

     Builds the answer file (uru-install.json) an unattended install reads. answers is the file without
    its secrets: root_password is hashed by control, and setup_key mints the setup key
    answers.enrollment carries, so it leaves that out. The servers join setup_key.cluster_id, as with a
    setup key made on its own, and minting it needs setup_token.manage on that cluster. The file is
    checked as the installer checks it, and a file that fails is a 422.

    Args:
        body (AnswerFileRequest | CreateInstallAnswerFileBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnswerFileEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AnswerFileRequest | CreateInstallAnswerFileBodyType0,
) -> Response[AnswerFileEnvelope | ErrorResponse]:
    """Build an install answer file

     Builds the answer file (uru-install.json) an unattended install reads. answers is the file without
    its secrets: root_password is hashed by control, and setup_key mints the setup key
    answers.enrollment carries, so it leaves that out. The servers join setup_key.cluster_id, as with a
    setup key made on its own, and minting it needs setup_token.manage on that cluster. The file is
    checked as the installer checks it, and a file that fails is a 422.

    Args:
        body (AnswerFileRequest | CreateInstallAnswerFileBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnswerFileEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: AnswerFileRequest | CreateInstallAnswerFileBodyType0,
) -> AnswerFileEnvelope | ErrorResponse | None:
    """Build an install answer file

     Builds the answer file (uru-install.json) an unattended install reads. answers is the file without
    its secrets: root_password is hashed by control, and setup_key mints the setup key
    answers.enrollment carries, so it leaves that out. The servers join setup_key.cluster_id, as with a
    setup key made on its own, and minting it needs setup_token.manage on that cluster. The file is
    checked as the installer checks it, and a file that fails is a 422.

    Args:
        body (AnswerFileRequest | CreateInstallAnswerFileBodyType0):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnswerFileEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
