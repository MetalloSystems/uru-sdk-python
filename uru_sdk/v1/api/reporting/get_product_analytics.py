from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.product_analytics_envelope import ProductAnalyticsEnvelope
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/product-analytics",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ProductAnalyticsEnvelope | None:
    if response.status_code == 200:
        response_200 = ProductAnalyticsEnvelope.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | ProductAnalyticsEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | ProductAnalyticsEnvelope]:
    """Get product analytics

     Whether control sends product analytics, and every event it may send with each property that event
    may carry, in plain words. Product analytics is turned on or off in Control Management on the
    control-plane appliance, or in control's config elsewhere, so nothing here changes it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProductAnalyticsEnvelope]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | ProductAnalyticsEnvelope | None:
    """Get product analytics

     Whether control sends product analytics, and every event it may send with each property that event
    may carry, in plain words. Product analytics is turned on or off in Control Management on the
    control-plane appliance, or in control's config elsewhere, so nothing here changes it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProductAnalyticsEnvelope
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | ProductAnalyticsEnvelope]:
    """Get product analytics

     Whether control sends product analytics, and every event it may send with each property that event
    may carry, in plain words. Product analytics is turned on or off in Control Management on the
    control-plane appliance, or in control's config elsewhere, so nothing here changes it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProductAnalyticsEnvelope]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | ProductAnalyticsEnvelope | None:
    """Get product analytics

     Whether control sends product analytics, and every event it may send with each property that event
    may carry, in plain words. Product analytics is turned on or off in Control Management on the
    control-plane appliance, or in control's config elsewhere, so nothing here changes it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProductAnalyticsEnvelope
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
