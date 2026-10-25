from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_cluster_vm_usage_include import GetClusterVMUsageInclude
from ...models.get_cluster_vm_usage_sort_by import GetClusterVMUsageSortBy
from ...models.vm_usage_report_envelope import VMUsageReportEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    range_: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    step: str | Unset = UNSET,
    sort_by: GetClusterVMUsageSortBy | Unset = GetClusterVMUsageSortBy.CPU,
    include: GetClusterVMUsageInclude | Unset = GetClusterVMUsageInclude.ALL,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["range"] = range_

    params["start"] = start

    params["end"] = end

    params["step"] = step

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include.value

    params["include"] = json_include

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/clusters/{id}/vms/usage".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | VMUsageReportEnvelope | None:
    if response.status_code == 200:
        response_200 = VMUsageReportEnvelope.from_dict(response.json())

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
) -> Response[ErrorResponse | VMUsageReportEnvelope]:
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
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    step: str | Unset = UNSET,
    sort_by: GetClusterVMUsageSortBy | Unset = GetClusterVMUsageSortBy.CPU,
    include: GetClusterVMUsageInclude | Unset = GetClusterVMUsageInclude.ALL,
    limit: int | Unset = 20,
) -> Response[ErrorResponse | VMUsageReportEnvelope]:
    """Get a report of how the VMs of a cluster use their resources

    Args:
        id (UUID):
        range_ (str | Unset):
        start (str | Unset):
        end (str | Unset):
        step (str | Unset):
        sort_by (GetClusterVMUsageSortBy | Unset):  Default: GetClusterVMUsageSortBy.CPU.
        include (GetClusterVMUsageInclude | Unset):  Default: GetClusterVMUsageInclude.ALL.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VMUsageReportEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        range_=range_,
        start=start,
        end=end,
        step=step,
        sort_by=sort_by,
        include=include,
        limit=limit,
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
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    step: str | Unset = UNSET,
    sort_by: GetClusterVMUsageSortBy | Unset = GetClusterVMUsageSortBy.CPU,
    include: GetClusterVMUsageInclude | Unset = GetClusterVMUsageInclude.ALL,
    limit: int | Unset = 20,
) -> ErrorResponse | VMUsageReportEnvelope | None:
    """Get a report of how the VMs of a cluster use their resources

    Args:
        id (UUID):
        range_ (str | Unset):
        start (str | Unset):
        end (str | Unset):
        step (str | Unset):
        sort_by (GetClusterVMUsageSortBy | Unset):  Default: GetClusterVMUsageSortBy.CPU.
        include (GetClusterVMUsageInclude | Unset):  Default: GetClusterVMUsageInclude.ALL.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VMUsageReportEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
        range_=range_,
        start=start,
        end=end,
        step=step,
        sort_by=sort_by,
        include=include,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    range_: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    step: str | Unset = UNSET,
    sort_by: GetClusterVMUsageSortBy | Unset = GetClusterVMUsageSortBy.CPU,
    include: GetClusterVMUsageInclude | Unset = GetClusterVMUsageInclude.ALL,
    limit: int | Unset = 20,
) -> Response[ErrorResponse | VMUsageReportEnvelope]:
    """Get a report of how the VMs of a cluster use their resources

    Args:
        id (UUID):
        range_ (str | Unset):
        start (str | Unset):
        end (str | Unset):
        step (str | Unset):
        sort_by (GetClusterVMUsageSortBy | Unset):  Default: GetClusterVMUsageSortBy.CPU.
        include (GetClusterVMUsageInclude | Unset):  Default: GetClusterVMUsageInclude.ALL.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | VMUsageReportEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        range_=range_,
        start=start,
        end=end,
        step=step,
        sort_by=sort_by,
        include=include,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    range_: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    step: str | Unset = UNSET,
    sort_by: GetClusterVMUsageSortBy | Unset = GetClusterVMUsageSortBy.CPU,
    include: GetClusterVMUsageInclude | Unset = GetClusterVMUsageInclude.ALL,
    limit: int | Unset = 20,
) -> ErrorResponse | VMUsageReportEnvelope | None:
    """Get a report of how the VMs of a cluster use their resources

    Args:
        id (UUID):
        range_ (str | Unset):
        start (str | Unset):
        end (str | Unset):
        step (str | Unset):
        sort_by (GetClusterVMUsageSortBy | Unset):  Default: GetClusterVMUsageSortBy.CPU.
        include (GetClusterVMUsageInclude | Unset):  Default: GetClusterVMUsageInclude.ALL.
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | VMUsageReportEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            range_=range_,
            start=start,
            end=end,
            step=step,
            sort_by=sort_by,
            include=include,
            limit=limit,
        )
    ).parsed
