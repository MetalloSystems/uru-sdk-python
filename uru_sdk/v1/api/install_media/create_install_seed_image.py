from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_install_seed_image_body_type_0 import CreateInstallSeedImageBodyType0
from ...models.seed_image_request import SeedImageRequest
from ...types import Response


def _get_kwargs(
    *,
    body: CreateInstallSeedImageBodyType0 | SeedImageRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/install-media/seed-image",
    }

    if isinstance(body, CreateInstallSeedImageBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateInstallSeedImageBodyType0 | SeedImageRequest,
) -> Response[Any]:
    """Build an install seed image

     Answers the bytes of an ISO 9660 image labeled URUSEED that carries the answer file, which an
    installer finds on any volume with that label. The answer file must pass the same checks as for the
    answer-file route.

    Args:
        body (CreateInstallSeedImageBodyType0 | SeedImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateInstallSeedImageBodyType0 | SeedImageRequest,
) -> Response[Any]:
    """Build an install seed image

     Answers the bytes of an ISO 9660 image labeled URUSEED that carries the answer file, which an
    installer finds on any volume with that label. The answer file must pass the same checks as for the
    answer-file route.

    Args:
        body (CreateInstallSeedImageBodyType0 | SeedImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
