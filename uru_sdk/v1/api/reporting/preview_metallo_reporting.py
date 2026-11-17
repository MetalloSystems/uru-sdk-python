from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.metallo_reporting_preview_envelope import MetalloReportingPreviewEnvelope
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/metallo-reporting/preview",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | MetalloReportingPreviewEnvelope | None:
    if response.status_code == 200:
        response_200 = MetalloReportingPreviewEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | MetalloReportingPreviewEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | MetalloReportingPreviewEnvelope]:
    """Preview the reports to Metallo

     The first crash report of the next pass, with how many crash records are due in all, and the usage
    report, exactly as control would send them now, each body shown in OTLP's JSON encoding though it is
    sent as protobuf. The license key in the Authorization header is never shown. While reporting is
    off, this is what turning it on now would send. Nothing is sent or changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MetalloReportingPreviewEnvelope]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | MetalloReportingPreviewEnvelope | None:
    """Preview the reports to Metallo

     The first crash report of the next pass, with how many crash records are due in all, and the usage
    report, exactly as control would send them now, each body shown in OTLP's JSON encoding though it is
    sent as protobuf. The license key in the Authorization header is never shown. While reporting is
    off, this is what turning it on now would send. Nothing is sent or changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MetalloReportingPreviewEnvelope
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | MetalloReportingPreviewEnvelope]:
    """Preview the reports to Metallo

     The first crash report of the next pass, with how many crash records are due in all, and the usage
    report, exactly as control would send them now, each body shown in OTLP's JSON encoding though it is
    sent as protobuf. The license key in the Authorization header is never shown. While reporting is
    off, this is what turning it on now would send. Nothing is sent or changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MetalloReportingPreviewEnvelope]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | MetalloReportingPreviewEnvelope | None:
    """Preview the reports to Metallo

     The first crash report of the next pass, with how many crash records are due in all, and the usage
    report, exactly as control would send them now, each body shown in OTLP's JSON encoding though it is
    sent as protobuf. The license key in the Authorization header is never shown. While reporting is
    off, this is what turning it on now would send. Nothing is sent or changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MetalloReportingPreviewEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
