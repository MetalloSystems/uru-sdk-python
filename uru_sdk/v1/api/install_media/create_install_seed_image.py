from http import HTTPStatus
from io import BytesIO
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_install_seed_image_body_type_0 import CreateInstallSeedImageBodyType0
from ...models.error_response import ErrorResponse
from ...models.seed_image_request import SeedImageRequest
from ...types import File, Response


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


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ErrorResponse | File | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 413:
        response_413 = ErrorResponse.from_dict(response.json())

        return response_413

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
) -> Response[ErrorResponse | File]:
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
) -> Response[ErrorResponse | File]:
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
        Response[ErrorResponse | File]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateInstallSeedImageBodyType0 | SeedImageRequest,
) -> ErrorResponse | File | None:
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
        ErrorResponse | File
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateInstallSeedImageBodyType0 | SeedImageRequest,
) -> Response[ErrorResponse | File]:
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
        Response[ErrorResponse | File]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateInstallSeedImageBodyType0 | SeedImageRequest,
) -> ErrorResponse | File | None:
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
        ErrorResponse | File
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
