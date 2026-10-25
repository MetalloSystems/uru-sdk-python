from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.setup_progress_envelope import SetupProgressEnvelope
from ...types import Response


def _get_kwargs(
    step: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/setup/steps/{step}".format(
            step=quote(str(step), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SetupProgressEnvelope | None:
    if response.status_code == 200:
        response_200 = SetupProgressEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | SetupProgressEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    step: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | SetupProgressEnvelope]:
    """Confirm a setup step

     Marks cluster, checks or identity done; doing it again changes nothing. license cannot be confirmed:
    it is done while a valid license is installed.

    Args:
        step (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SetupProgressEnvelope]
    """

    kwargs = _get_kwargs(
        step=step,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    step: str,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | SetupProgressEnvelope | None:
    """Confirm a setup step

     Marks cluster, checks or identity done; doing it again changes nothing. license cannot be confirmed:
    it is done while a valid license is installed.

    Args:
        step (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SetupProgressEnvelope
    """

    return sync_detailed(
        step=step,
        client=client,
    ).parsed


async def asyncio_detailed(
    step: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | SetupProgressEnvelope]:
    """Confirm a setup step

     Marks cluster, checks or identity done; doing it again changes nothing. license cannot be confirmed:
    it is done while a valid license is installed.

    Args:
        step (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SetupProgressEnvelope]
    """

    kwargs = _get_kwargs(
        step=step,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    step: str,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | SetupProgressEnvelope | None:
    """Confirm a setup step

     Marks cluster, checks or identity done; doing it again changes nothing. license cannot be confirmed:
    it is done while a valid license is installed.

    Args:
        step (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SetupProgressEnvelope
    """

    return (
        await asyncio_detailed(
            step=step,
            client=client,
        )
    ).parsed
