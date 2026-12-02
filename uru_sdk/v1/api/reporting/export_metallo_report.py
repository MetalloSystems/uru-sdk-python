from http import HTTPStatus
from io import BytesIO
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...types import File, Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/metallo-reporting/export",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ErrorResponse | File | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | File]:
    """Download the report to Metallo

     A zip of every crash record kept, reported or not, and the usage of the last seven days, for a site
    with no way to Metallo to send by hand. It holds logs.jsonl and metrics.jsonl, one OTLP JSON request
    body per line as OpenTelemetry's file exporter writes them, built and redacted exactly as the
    reports control sends. It works with reporting off and without a license, and it sends, marks and
    changes nothing. Each download is audited.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | File]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | File | None:
    """Download the report to Metallo

     A zip of every crash record kept, reported or not, and the usage of the last seven days, for a site
    with no way to Metallo to send by hand. It holds logs.jsonl and metrics.jsonl, one OTLP JSON request
    body per line as OpenTelemetry's file exporter writes them, built and redacted exactly as the
    reports control sends. It works with reporting off and without a license, and it sends, marks and
    changes nothing. Each download is audited.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | File
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | File]:
    """Download the report to Metallo

     A zip of every crash record kept, reported or not, and the usage of the last seven days, for a site
    with no way to Metallo to send by hand. It holds logs.jsonl and metrics.jsonl, one OTLP JSON request
    body per line as OpenTelemetry's file exporter writes them, built and redacted exactly as the
    reports control sends. It works with reporting off and without a license, and it sends, marks and
    changes nothing. Each download is audited.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | File]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | File | None:
    """Download the report to Metallo

     A zip of every crash record kept, reported or not, and the usage of the last seven days, for a site
    with no way to Metallo to send by hand. It holds logs.jsonl and metrics.jsonl, one OTLP JSON request
    body per line as OpenTelemetry's file exporter writes them, built and redacted exactly as the
    reports control sends. It works with reporting off and without a license, and it sends, marks and
    changes nothing. Each download is audited.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | File
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
