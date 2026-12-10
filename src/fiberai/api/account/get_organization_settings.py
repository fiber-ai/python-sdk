from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_organization_settings_response_200 import GetOrganizationSettingsResponse200
from ...models.get_organization_settings_response_400 import GetOrganizationSettingsResponse400
from ...models.get_organization_settings_response_401 import GetOrganizationSettingsResponse401
from ...models.get_organization_settings_response_402 import GetOrganizationSettingsResponse402
from ...models.get_organization_settings_response_403 import GetOrganizationSettingsResponse403
from ...models.get_organization_settings_response_404 import GetOrganizationSettingsResponse404
from ...models.get_organization_settings_response_422 import GetOrganizationSettingsResponse422
from ...models.get_organization_settings_response_429 import GetOrganizationSettingsResponse429
from ...models.get_organization_settings_response_500 import GetOrganizationSettingsResponse500
from ...models.get_organization_settings_response_503 import GetOrganizationSettingsResponse503
from ...types import UNSET, Response


def _get_kwargs(
    *,
    api_key: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["apiKey"] = api_key

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organization-settings",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    GetOrganizationSettingsResponse200
    | GetOrganizationSettingsResponse400
    | GetOrganizationSettingsResponse401
    | GetOrganizationSettingsResponse402
    | GetOrganizationSettingsResponse403
    | GetOrganizationSettingsResponse404
    | GetOrganizationSettingsResponse422
    | GetOrganizationSettingsResponse429
    | GetOrganizationSettingsResponse500
    | GetOrganizationSettingsResponse503
    | None
):
    if response.status_code == 200:
        response_200 = GetOrganizationSettingsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetOrganizationSettingsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetOrganizationSettingsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = GetOrganizationSettingsResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = GetOrganizationSettingsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetOrganizationSettingsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetOrganizationSettingsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetOrganizationSettingsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetOrganizationSettingsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = GetOrganizationSettingsResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    GetOrganizationSettingsResponse200
    | GetOrganizationSettingsResponse400
    | GetOrganizationSettingsResponse401
    | GetOrganizationSettingsResponse402
    | GetOrganizationSettingsResponse403
    | GetOrganizationSettingsResponse404
    | GetOrganizationSettingsResponse422
    | GetOrganizationSettingsResponse429
    | GetOrganizationSettingsResponse500
    | GetOrganizationSettingsResponse503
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
) -> Response[
    GetOrganizationSettingsResponse200
    | GetOrganizationSettingsResponse400
    | GetOrganizationSettingsResponse401
    | GetOrganizationSettingsResponse402
    | GetOrganizationSettingsResponse403
    | GetOrganizationSettingsResponse404
    | GetOrganizationSettingsResponse422
    | GetOrganizationSettingsResponse429
    | GetOrganizationSettingsResponse500
    | GetOrganizationSettingsResponse503
]:
    """Get organization settings

     Returns your organization's current value for every setting. A setting you never changed has its
    default value. GET /v1/organization-settings/definitions describes each setting.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetOrganizationSettingsResponse200 | GetOrganizationSettingsResponse400 | GetOrganizationSettingsResponse401 | GetOrganizationSettingsResponse402 | GetOrganizationSettingsResponse403 | GetOrganizationSettingsResponse404 | GetOrganizationSettingsResponse422 | GetOrganizationSettingsResponse429 | GetOrganizationSettingsResponse500 | GetOrganizationSettingsResponse503]
    """

    kwargs = _get_kwargs(
        api_key=api_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
) -> (
    GetOrganizationSettingsResponse200
    | GetOrganizationSettingsResponse400
    | GetOrganizationSettingsResponse401
    | GetOrganizationSettingsResponse402
    | GetOrganizationSettingsResponse403
    | GetOrganizationSettingsResponse404
    | GetOrganizationSettingsResponse422
    | GetOrganizationSettingsResponse429
    | GetOrganizationSettingsResponse500
    | GetOrganizationSettingsResponse503
    | None
):
    """Get organization settings

     Returns your organization's current value for every setting. A setting you never changed has its
    default value. GET /v1/organization-settings/definitions describes each setting.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetOrganizationSettingsResponse200 | GetOrganizationSettingsResponse400 | GetOrganizationSettingsResponse401 | GetOrganizationSettingsResponse402 | GetOrganizationSettingsResponse403 | GetOrganizationSettingsResponse404 | GetOrganizationSettingsResponse422 | GetOrganizationSettingsResponse429 | GetOrganizationSettingsResponse500 | GetOrganizationSettingsResponse503
    """

    return sync_detailed(
        client=client,
        api_key=api_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
) -> Response[
    GetOrganizationSettingsResponse200
    | GetOrganizationSettingsResponse400
    | GetOrganizationSettingsResponse401
    | GetOrganizationSettingsResponse402
    | GetOrganizationSettingsResponse403
    | GetOrganizationSettingsResponse404
    | GetOrganizationSettingsResponse422
    | GetOrganizationSettingsResponse429
    | GetOrganizationSettingsResponse500
    | GetOrganizationSettingsResponse503
]:
    """Get organization settings

     Returns your organization's current value for every setting. A setting you never changed has its
    default value. GET /v1/organization-settings/definitions describes each setting.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetOrganizationSettingsResponse200 | GetOrganizationSettingsResponse400 | GetOrganizationSettingsResponse401 | GetOrganizationSettingsResponse402 | GetOrganizationSettingsResponse403 | GetOrganizationSettingsResponse404 | GetOrganizationSettingsResponse422 | GetOrganizationSettingsResponse429 | GetOrganizationSettingsResponse500 | GetOrganizationSettingsResponse503]
    """

    kwargs = _get_kwargs(
        api_key=api_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
) -> (
    GetOrganizationSettingsResponse200
    | GetOrganizationSettingsResponse400
    | GetOrganizationSettingsResponse401
    | GetOrganizationSettingsResponse402
    | GetOrganizationSettingsResponse403
    | GetOrganizationSettingsResponse404
    | GetOrganizationSettingsResponse422
    | GetOrganizationSettingsResponse429
    | GetOrganizationSettingsResponse500
    | GetOrganizationSettingsResponse503
    | None
):
    """Get organization settings

     Returns your organization's current value for every setting. A setting you never changed has its
    default value. GET /v1/organization-settings/definitions describes each setting.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetOrganizationSettingsResponse200 | GetOrganizationSettingsResponse400 | GetOrganizationSettingsResponse401 | GetOrganizationSettingsResponse402 | GetOrganizationSettingsResponse403 | GetOrganizationSettingsResponse404 | GetOrganizationSettingsResponse422 | GetOrganizationSettingsResponse429 | GetOrganizationSettingsResponse500 | GetOrganizationSettingsResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            api_key=api_key,
        )
    ).parsed
