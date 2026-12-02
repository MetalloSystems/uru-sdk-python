from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.audit_page_envelope import AuditPageEnvelope
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    action: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["actor"] = actor

    params["resource_type"] = resource_type

    params["action"] = action

    params["limit"] = limit

    params["cursor"] = cursor

    json_cluster_id: str | Unset = UNSET
    if not isinstance(cluster_id, Unset):
        json_cluster_id = str(cluster_id)
    params["cluster_id"] = json_cluster_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/audit",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuditPageEnvelope | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AuditPageEnvelope.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AuditPageEnvelope | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    action: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> Response[AuditPageEnvelope | ErrorResponse]:
    """List audit entries

     Requires audit.read on some object, and lists only the entries the caller holds audit.read for:
    through the object an entry is about, or where that object was once it is gone, and through the
    fleet for an entry about no object. Keyset-paginated: pass the previous page's next_cursor to fetch
    the next one.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        actor (str | Unset):
        resource_type (str | Unset):
        action (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        cluster_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuditPageEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        actor=actor,
        resource_type=resource_type,
        action=action,
        limit=limit,
        cursor=cursor,
        cluster_id=cluster_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    action: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> AuditPageEnvelope | ErrorResponse | None:
    """List audit entries

     Requires audit.read on some object, and lists only the entries the caller holds audit.read for:
    through the object an entry is about, or where that object was once it is gone, and through the
    fleet for an entry about no object. Keyset-paginated: pass the previous page's next_cursor to fetch
    the next one.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        actor (str | Unset):
        resource_type (str | Unset):
        action (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        cluster_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuditPageEnvelope | ErrorResponse
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        actor=actor,
        resource_type=resource_type,
        action=action,
        limit=limit,
        cursor=cursor,
        cluster_id=cluster_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    action: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> Response[AuditPageEnvelope | ErrorResponse]:
    """List audit entries

     Requires audit.read on some object, and lists only the entries the caller holds audit.read for:
    through the object an entry is about, or where that object was once it is gone, and through the
    fleet for an entry about no object. Keyset-paginated: pass the previous page's next_cursor to fetch
    the next one.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        actor (str | Unset):
        resource_type (str | Unset):
        action (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        cluster_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuditPageEnvelope | ErrorResponse]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        actor=actor,
        resource_type=resource_type,
        action=action,
        limit=limit,
        cursor=cursor,
        cluster_id=cluster_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    actor: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    action: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    cluster_id: UUID | Unset = UNSET,
) -> AuditPageEnvelope | ErrorResponse | None:
    """List audit entries

     Requires audit.read on some object, and lists only the entries the caller holds audit.read for:
    through the object an entry is about, or where that object was once it is gone, and through the
    fleet for an entry about no object. Keyset-paginated: pass the previous page's next_cursor to fetch
    the next one.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        actor (str | Unset):
        resource_type (str | Unset):
        action (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        cluster_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuditPageEnvelope | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            actor=actor,
            resource_type=resource_type,
            action=action,
            limit=limit,
            cursor=cursor,
            cluster_id=cluster_id,
        )
    ).parsed
