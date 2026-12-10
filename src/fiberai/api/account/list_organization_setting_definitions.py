from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_organization_setting_definitions_response_200 import ListOrganizationSettingDefinitionsResponse200
from ...models.list_organization_setting_definitions_response_400 import ListOrganizationSettingDefinitionsResponse400
from ...models.list_organization_setting_definitions_response_401 import ListOrganizationSettingDefinitionsResponse401
from ...models.list_organization_setting_definitions_response_402 import ListOrganizationSettingDefinitionsResponse402
from ...models.list_organization_setting_definitions_response_403 import ListOrganizationSettingDefinitionsResponse403
from ...models.list_organization_setting_definitions_response_404 import ListOrganizationSettingDefinitionsResponse404
from ...models.list_organization_setting_definitions_response_422 import ListOrganizationSettingDefinitionsResponse422
from ...models.list_organization_setting_definitions_response_429 import ListOrganizationSettingDefinitionsResponse429
from ...models.list_organization_setting_definitions_response_500 import ListOrganizationSettingDefinitionsResponse500
from ...models.list_organization_setting_definitions_response_503 import ListOrganizationSettingDefinitionsResponse503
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
        "url": "/v1/organization-settings/definitions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ListOrganizationSettingDefinitionsResponse200
    | ListOrganizationSettingDefinitionsResponse400
    | ListOrganizationSettingDefinitionsResponse401
    | ListOrganizationSettingDefinitionsResponse402
    | ListOrganizationSettingDefinitionsResponse403
    | ListOrganizationSettingDefinitionsResponse404
    | ListOrganizationSettingDefinitionsResponse422
    | ListOrganizationSettingDefinitionsResponse429
    | ListOrganizationSettingDefinitionsResponse500
    | ListOrganizationSettingDefinitionsResponse503
    | None
):
    if response.status_code == 200:
        response_200 = ListOrganizationSettingDefinitionsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ListOrganizationSettingDefinitionsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ListOrganizationSettingDefinitionsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ListOrganizationSettingDefinitionsResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ListOrganizationSettingDefinitionsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ListOrganizationSettingDefinitionsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ListOrganizationSettingDefinitionsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ListOrganizationSettingDefinitionsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListOrganizationSettingDefinitionsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ListOrganizationSettingDefinitionsResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ListOrganizationSettingDefinitionsResponse200
    | ListOrganizationSettingDefinitionsResponse400
    | ListOrganizationSettingDefinitionsResponse401
    | ListOrganizationSettingDefinitionsResponse402
    | ListOrganizationSettingDefinitionsResponse403
    | ListOrganizationSettingDefinitionsResponse404
    | ListOrganizationSettingDefinitionsResponse422
    | ListOrganizationSettingDefinitionsResponse429
    | ListOrganizationSettingDefinitionsResponse500
    | ListOrganizationSettingDefinitionsResponse503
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
    ListOrganizationSettingDefinitionsResponse200
    | ListOrganizationSettingDefinitionsResponse400
    | ListOrganizationSettingDefinitionsResponse401
    | ListOrganizationSettingDefinitionsResponse402
    | ListOrganizationSettingDefinitionsResponse403
    | ListOrganizationSettingDefinitionsResponse404
    | ListOrganizationSettingDefinitionsResponse422
    | ListOrganizationSettingDefinitionsResponse429
    | ListOrganizationSettingDefinitionsResponse500
    | ListOrganizationSettingDefinitionsResponse503
]:
    """List organization setting definitions

     Lists every setting your organization can change, with its name, description and default value. Read
    your current values with GET /v1/organization-settings, change them with POST /v1/organization-
    settings/update, or put them all back to their defaults with POST /v1/organization-settings/reset.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListOrganizationSettingDefinitionsResponse200 | ListOrganizationSettingDefinitionsResponse400 | ListOrganizationSettingDefinitionsResponse401 | ListOrganizationSettingDefinitionsResponse402 | ListOrganizationSettingDefinitionsResponse403 | ListOrganizationSettingDefinitionsResponse404 | ListOrganizationSettingDefinitionsResponse422 | ListOrganizationSettingDefinitionsResponse429 | ListOrganizationSettingDefinitionsResponse500 | ListOrganizationSettingDefinitionsResponse503]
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
    ListOrganizationSettingDefinitionsResponse200
    | ListOrganizationSettingDefinitionsResponse400
    | ListOrganizationSettingDefinitionsResponse401
    | ListOrganizationSettingDefinitionsResponse402
    | ListOrganizationSettingDefinitionsResponse403
    | ListOrganizationSettingDefinitionsResponse404
    | ListOrganizationSettingDefinitionsResponse422
    | ListOrganizationSettingDefinitionsResponse429
    | ListOrganizationSettingDefinitionsResponse500
    | ListOrganizationSettingDefinitionsResponse503
    | None
):
    """List organization setting definitions

     Lists every setting your organization can change, with its name, description and default value. Read
    your current values with GET /v1/organization-settings, change them with POST /v1/organization-
    settings/update, or put them all back to their defaults with POST /v1/organization-settings/reset.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListOrganizationSettingDefinitionsResponse200 | ListOrganizationSettingDefinitionsResponse400 | ListOrganizationSettingDefinitionsResponse401 | ListOrganizationSettingDefinitionsResponse402 | ListOrganizationSettingDefinitionsResponse403 | ListOrganizationSettingDefinitionsResponse404 | ListOrganizationSettingDefinitionsResponse422 | ListOrganizationSettingDefinitionsResponse429 | ListOrganizationSettingDefinitionsResponse500 | ListOrganizationSettingDefinitionsResponse503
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
    ListOrganizationSettingDefinitionsResponse200
    | ListOrganizationSettingDefinitionsResponse400
    | ListOrganizationSettingDefinitionsResponse401
    | ListOrganizationSettingDefinitionsResponse402
    | ListOrganizationSettingDefinitionsResponse403
    | ListOrganizationSettingDefinitionsResponse404
    | ListOrganizationSettingDefinitionsResponse422
    | ListOrganizationSettingDefinitionsResponse429
    | ListOrganizationSettingDefinitionsResponse500
    | ListOrganizationSettingDefinitionsResponse503
]:
    """List organization setting definitions

     Lists every setting your organization can change, with its name, description and default value. Read
    your current values with GET /v1/organization-settings, change them with POST /v1/organization-
    settings/update, or put them all back to their defaults with POST /v1/organization-settings/reset.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListOrganizationSettingDefinitionsResponse200 | ListOrganizationSettingDefinitionsResponse400 | ListOrganizationSettingDefinitionsResponse401 | ListOrganizationSettingDefinitionsResponse402 | ListOrganizationSettingDefinitionsResponse403 | ListOrganizationSettingDefinitionsResponse404 | ListOrganizationSettingDefinitionsResponse422 | ListOrganizationSettingDefinitionsResponse429 | ListOrganizationSettingDefinitionsResponse500 | ListOrganizationSettingDefinitionsResponse503]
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
    ListOrganizationSettingDefinitionsResponse200
    | ListOrganizationSettingDefinitionsResponse400
    | ListOrganizationSettingDefinitionsResponse401
    | ListOrganizationSettingDefinitionsResponse402
    | ListOrganizationSettingDefinitionsResponse403
    | ListOrganizationSettingDefinitionsResponse404
    | ListOrganizationSettingDefinitionsResponse422
    | ListOrganizationSettingDefinitionsResponse429
    | ListOrganizationSettingDefinitionsResponse500
    | ListOrganizationSettingDefinitionsResponse503
    | None
):
    """List organization setting definitions

     Lists every setting your organization can change, with its name, description and default value. Read
    your current values with GET /v1/organization-settings, change them with POST /v1/organization-
    settings/update, or put them all back to their defaults with POST /v1/organization-settings/reset.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        api_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListOrganizationSettingDefinitionsResponse200 | ListOrganizationSettingDefinitionsResponse400 | ListOrganizationSettingDefinitionsResponse401 | ListOrganizationSettingDefinitionsResponse402 | ListOrganizationSettingDefinitionsResponse403 | ListOrganizationSettingDefinitionsResponse404 | ListOrganizationSettingDefinitionsResponse422 | ListOrganizationSettingDefinitionsResponse429 | ListOrganizationSettingDefinitionsResponse500 | ListOrganizationSettingDefinitionsResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            api_key=api_key,
        )
    ).parsed
