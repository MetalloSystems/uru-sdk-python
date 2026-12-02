from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.scim_token_created_envelope import SCIMTokenCreatedEnvelope
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity-providers/{id}/scim/enable".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SCIMTokenCreatedEnvelope | None:
    if response.status_code == 200:
        response_200 = SCIMTokenCreatedEnvelope.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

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
) -> Response[ErrorResponse | SCIMTokenCreatedEnvelope]:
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
) -> Response[ErrorResponse | SCIMTokenCreatedEnvelope]:
    """Turn on provisioning

     Lets an Entra ID or Okta provider provision users and groups over SCIM, and answers its SCIM base
    URL and its first provisioning token. From then on the provider's pushes alone set its groups'
    members: groups it has not pushed lose the members sign-ins recorded, and every group and its
    permissions stay. The token is shown only once: control keeps only its hash. The provider sends it
    as a bearer token, and it works only on this provider's base URL, never on this API. It does not
    expire. Another provider type, or a provider already provisioning, answers 409. A control whose
    http.auth.base_url is not https answers 422, localhost excepted, since the provider would send its
    token in the clear. The access allowlist applies to the provider's calls too. A request made with an
    API token answers 403: sign in to do it. Not available to AI clients.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SCIMTokenCreatedEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | SCIMTokenCreatedEnvelope | None:
    """Turn on provisioning

     Lets an Entra ID or Okta provider provision users and groups over SCIM, and answers its SCIM base
    URL and its first provisioning token. From then on the provider's pushes alone set its groups'
    members: groups it has not pushed lose the members sign-ins recorded, and every group and its
    permissions stay. The token is shown only once: control keeps only its hash. The provider sends it
    as a bearer token, and it works only on this provider's base URL, never on this API. It does not
    expire. Another provider type, or a provider already provisioning, answers 409. A control whose
    http.auth.base_url is not https answers 422, localhost excepted, since the provider would send its
    token in the clear. The access allowlist applies to the provider's calls too. A request made with an
    API token answers 403: sign in to do it. Not available to AI clients.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SCIMTokenCreatedEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | SCIMTokenCreatedEnvelope]:
    """Turn on provisioning

     Lets an Entra ID or Okta provider provision users and groups over SCIM, and answers its SCIM base
    URL and its first provisioning token. From then on the provider's pushes alone set its groups'
    members: groups it has not pushed lose the members sign-ins recorded, and every group and its
    permissions stay. The token is shown only once: control keeps only its hash. The provider sends it
    as a bearer token, and it works only on this provider's base URL, never on this API. It does not
    expire. Another provider type, or a provider already provisioning, answers 409. A control whose
    http.auth.base_url is not https answers 422, localhost excepted, since the provider would send its
    token in the clear. The access allowlist applies to the provider's calls too. A request made with an
    API token answers 403: sign in to do it. Not available to AI clients.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SCIMTokenCreatedEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | SCIMTokenCreatedEnvelope | None:
    """Turn on provisioning

     Lets an Entra ID or Okta provider provision users and groups over SCIM, and answers its SCIM base
    URL and its first provisioning token. From then on the provider's pushes alone set its groups'
    members: groups it has not pushed lose the members sign-ins recorded, and every group and its
    permissions stay. The token is shown only once: control keeps only its hash. The provider sends it
    as a bearer token, and it works only on this provider's base URL, never on this API. It does not
    expire. Another provider type, or a provider already provisioning, answers 409. A control whose
    http.auth.base_url is not https answers 422, localhost excepted, since the provider would send its
    token in the clear. The access allowlist applies to the provider's calls too. A request made with an
    API token answers 403: sign in to do it. Not available to AI clients.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SCIMTokenCreatedEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
