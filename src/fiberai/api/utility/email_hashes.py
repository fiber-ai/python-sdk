from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.email_hashes_response_200 import EmailHashesResponse200
from ...models.email_hashes_response_400 import EmailHashesResponse400
from ...models.email_hashes_response_401 import EmailHashesResponse401
from ...models.email_hashes_response_402 import EmailHashesResponse402
from ...models.email_hashes_response_403 import EmailHashesResponse403
from ...models.email_hashes_response_404 import EmailHashesResponse404
from ...models.email_hashes_response_422 import EmailHashesResponse422
from ...models.email_hashes_response_429 import EmailHashesResponse429
from ...models.email_hashes_response_500 import EmailHashesResponse500
from ...models.email_hashes_response_503 import EmailHashesResponse503
from ...types import UNSET, Response


def _get_kwargs(
    *,
    api_key: str,
    emails: list[str],
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["apiKey"] = api_key

    json_emails = emails

    params["emails"] = json_emails

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/email-hashes",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    EmailHashesResponse200
    | EmailHashesResponse400
    | EmailHashesResponse401
    | EmailHashesResponse402
    | EmailHashesResponse403
    | EmailHashesResponse404
    | EmailHashesResponse422
    | EmailHashesResponse429
    | EmailHashesResponse500
    | EmailHashesResponse503
    | None
):
    if response.status_code == 200:
        response_200 = EmailHashesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = EmailHashesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = EmailHashesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = EmailHashesResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = EmailHashesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = EmailHashesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = EmailHashesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = EmailHashesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = EmailHashesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = EmailHashesResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    EmailHashesResponse200
    | EmailHashesResponse400
    | EmailHashesResponse401
    | EmailHashesResponse402
    | EmailHashesResponse403
    | EmailHashesResponse404
    | EmailHashesResponse422
    | EmailHashesResponse429
    | EmailHashesResponse500
    | EmailHashesResponse503
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
    emails: list[str],
) -> Response[
    EmailHashesResponse200
    | EmailHashesResponse400
    | EmailHashesResponse401
    | EmailHashesResponse402
    | EmailHashesResponse403
    | EmailHashesResponse404
    | EmailHashesResponse422
    | EmailHashesResponse429
    | EmailHashesResponse500
    | EmailHashesResponse503
]:
    """Hash email addresses

     Hashes email addresses into the digests ad platforms accept, so an audience can be uploaded without
    reimplementing each platform's normalization rules.

    Accepts up to 100 addresses and returns one result per address, in the same order. An input that is
    not a usable address is reported as a `rejected` result rather than failing the request.

    <span>⚡ <strong>Rate limit:</strong> 600 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):
        emails (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EmailHashesResponse200 | EmailHashesResponse400 | EmailHashesResponse401 | EmailHashesResponse402 | EmailHashesResponse403 | EmailHashesResponse404 | EmailHashesResponse422 | EmailHashesResponse429 | EmailHashesResponse500 | EmailHashesResponse503]
    """

    kwargs = _get_kwargs(
        api_key=api_key,
        emails=emails,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
    emails: list[str],
) -> (
    EmailHashesResponse200
    | EmailHashesResponse400
    | EmailHashesResponse401
    | EmailHashesResponse402
    | EmailHashesResponse403
    | EmailHashesResponse404
    | EmailHashesResponse422
    | EmailHashesResponse429
    | EmailHashesResponse500
    | EmailHashesResponse503
    | None
):
    """Hash email addresses

     Hashes email addresses into the digests ad platforms accept, so an audience can be uploaded without
    reimplementing each platform's normalization rules.

    Accepts up to 100 addresses and returns one result per address, in the same order. An input that is
    not a usable address is reported as a `rejected` result rather than failing the request.

    <span>⚡ <strong>Rate limit:</strong> 600 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):
        emails (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EmailHashesResponse200 | EmailHashesResponse400 | EmailHashesResponse401 | EmailHashesResponse402 | EmailHashesResponse403 | EmailHashesResponse404 | EmailHashesResponse422 | EmailHashesResponse429 | EmailHashesResponse500 | EmailHashesResponse503
    """

    return sync_detailed(
        client=client,
        api_key=api_key,
        emails=emails,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
    emails: list[str],
) -> Response[
    EmailHashesResponse200
    | EmailHashesResponse400
    | EmailHashesResponse401
    | EmailHashesResponse402
    | EmailHashesResponse403
    | EmailHashesResponse404
    | EmailHashesResponse422
    | EmailHashesResponse429
    | EmailHashesResponse500
    | EmailHashesResponse503
]:
    """Hash email addresses

     Hashes email addresses into the digests ad platforms accept, so an audience can be uploaded without
    reimplementing each platform's normalization rules.

    Accepts up to 100 addresses and returns one result per address, in the same order. An input that is
    not a usable address is reported as a `rejected` result rather than failing the request.

    <span>⚡ <strong>Rate limit:</strong> 600 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):
        emails (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EmailHashesResponse200 | EmailHashesResponse400 | EmailHashesResponse401 | EmailHashesResponse402 | EmailHashesResponse403 | EmailHashesResponse404 | EmailHashesResponse422 | EmailHashesResponse429 | EmailHashesResponse500 | EmailHashesResponse503]
    """

    kwargs = _get_kwargs(
        api_key=api_key,
        emails=emails,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
    emails: list[str],
) -> (
    EmailHashesResponse200
    | EmailHashesResponse400
    | EmailHashesResponse401
    | EmailHashesResponse402
    | EmailHashesResponse403
    | EmailHashesResponse404
    | EmailHashesResponse422
    | EmailHashesResponse429
    | EmailHashesResponse500
    | EmailHashesResponse503
    | None
):
    """Hash email addresses

     Hashes email addresses into the digests ad platforms accept, so an audience can be uploaded without
    reimplementing each platform's normalization rules.

    Accepts up to 100 addresses and returns one result per address, in the same order. An input that is
    not a usable address is reported as a `rejected` result rather than failing the request.

    <span>⚡ <strong>Rate limit:</strong> 600 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):
        emails (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EmailHashesResponse200 | EmailHashesResponse400 | EmailHashesResponse401 | EmailHashesResponse402 | EmailHashesResponse403 | EmailHashesResponse404 | EmailHashesResponse422 | EmailHashesResponse429 | EmailHashesResponse500 | EmailHashesResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            api_key=api_key,
            emails=emails,
        )
    ).parsed
