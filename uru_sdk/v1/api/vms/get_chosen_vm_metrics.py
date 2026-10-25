from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cluster_vm_metrics_envelope import ClusterVMMetricsEnvelope
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    vm_ids: str,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["vm_ids"] = vm_ids

    params["range"] = range_

    params["step"] = step

    params["start"] = start

    params["end"] = end

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/clusters/{id}/vms/metrics".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ClusterVMMetricsEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = ClusterVMMetricsEnvelope.from_dict(response.json())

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
) -> Response[ClusterVMMetricsEnvelope | ErrorResponse]:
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
    vm_ids: str,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> Response[ClusterVMMetricsEnvelope | ErrorResponse]:
    """Get metrics of chosen VMs

    Args:
        id (UUID):
        vm_ids (str):
        range_ (str | Unset):
        step (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClusterVMMetricsEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        vm_ids=vm_ids,
        range_=range_,
        step=step,
        start=start,
        end=end,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    vm_ids: str,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> ClusterVMMetricsEnvelope | ErrorResponse | None:
    """Get metrics of chosen VMs

    Args:
        id (UUID):
        vm_ids (str):
        range_ (str | Unset):
        step (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClusterVMMetricsEnvelope | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        vm_ids=vm_ids,
        range_=range_,
        step=step,
        start=start,
        end=end,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    vm_ids: str,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> Response[ClusterVMMetricsEnvelope | ErrorResponse]:
    """Get metrics of chosen VMs

    Args:
        id (UUID):
        vm_ids (str):
        range_ (str | Unset):
        step (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClusterVMMetricsEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        vm_ids=vm_ids,
        range_=range_,
        step=step,
        start=start,
        end=end,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    vm_ids: str,
    range_: str | Unset = UNSET,
    step: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
) -> ClusterVMMetricsEnvelope | ErrorResponse | None:
    """Get metrics of chosen VMs

    Args:
        id (UUID):
        vm_ids (str):
        range_ (str | Unset):
        step (str | Unset):
        start (str | Unset):
        end (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClusterVMMetricsEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            vm_ids=vm_ids,
            range_=range_,
            step=step,
            start=start,
            end=end,
        )
    ).parsed
