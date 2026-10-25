from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.deployment_checks_envelope import DeploymentChecksEnvelope
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/setup/checks",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeploymentChecksEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = DeploymentChecksEnvelope.from_dict(response.json())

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
) -> Response[DeploymentChecksEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[DeploymentChecksEnvelope | ErrorResponse]:
    """Get the deployment check

     The config-file settings the setup wizard reviews: the addresses nodes are handed at enrollment,
    whether certificates are issued, and which optional services are configured. Captured at startup;
    changing one means editing config.json and restarting uru-control.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploymentChecksEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> DeploymentChecksEnvelope | ErrorResponse | None:
    """Get the deployment check

     The config-file settings the setup wizard reviews: the addresses nodes are handed at enrollment,
    whether certificates are issued, and which optional services are configured. Captured at startup;
    changing one means editing config.json and restarting uru-control.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploymentChecksEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[DeploymentChecksEnvelope | ErrorResponse]:
    """Get the deployment check

     The config-file settings the setup wizard reviews: the addresses nodes are handed at enrollment,
    whether certificates are issued, and which optional services are configured. Captured at startup;
    changing one means editing config.json and restarting uru-control.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploymentChecksEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> DeploymentChecksEnvelope | ErrorResponse | None:
    """Get the deployment check

     The config-file settings the setup wizard reviews: the addresses nodes are handed at enrollment,
    whether certificates are issued, and which optional services are configured. Captured at startup;
    changing one means editing config.json and restarting uru-control.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploymentChecksEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
