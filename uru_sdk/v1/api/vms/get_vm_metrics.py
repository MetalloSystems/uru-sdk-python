from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.metrics_envelope import MetricsEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["range"] = range_

    params["step"] = step

    params["start"] = start

    params["end"] = end

    params["include_system"] = include_system

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/vms/{id}/metrics".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | MetricsEnvelope | None:
    if response.status_code == 200:
        response_200 = MetricsEnvelope.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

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
) -> Response[ErrorResponse | MetricsEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
) -> Response[ErrorResponse | MetricsEnvelope]:
    """Get VM metrics

    Args:
        id (UUID):
        range_ (str | Unset):
        step (str | Unset):
        start (str | Unset):
        end (str | Unset):
        include_system (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MetricsEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        range_=range_,
        step=step,
        start=start,
        end=end,
        include_system=include_system,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
) -> ErrorResponse | MetricsEnvelope | None:
    """Get VM metrics

    Args:
        id (UUID):
        range_ (str | Unset):
        step (str | Unset):
        start (str | Unset):
        end (str | Unset):
        include_system (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MetricsEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
        range_=range_,
        step=step,
        start=start,
        end=end,
        include_system=include_system,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
) -> Response[ErrorResponse | MetricsEnvelope]:
    """Get VM metrics

    Args:
        id (UUID):
        range_ (str | Unset):
        step (str | Unset):
        start (str | Unset):
        end (str | Unset):
        include_system (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MetricsEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        range_=range_,
        step=step,
        start=start,
        end=end,
        include_system=include_system,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    include_system: bool | Unset = UNSET,
) -> ErrorResponse | MetricsEnvelope | None:
    """Get VM metrics

    Args:
        id (UUID):
        range_ (str | Unset):
        step (str | Unset):
        start (str | Unset):
        end (str | Unset):
        include_system (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MetricsEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            range_=range_,
            step=step,
            start=start,
            end=end,
            include_system=include_system,
        )
    ).parsed
