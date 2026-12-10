from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.reset_organization_settings_body import ResetOrganizationSettingsBody
from ...models.reset_organization_settings_response_200 import ResetOrganizationSettingsResponse200
from ...models.reset_organization_settings_response_400 import ResetOrganizationSettingsResponse400
from ...models.reset_organization_settings_response_401 import ResetOrganizationSettingsResponse401
from ...models.reset_organization_settings_response_402 import ResetOrganizationSettingsResponse402
from ...models.reset_organization_settings_response_403 import ResetOrganizationSettingsResponse403
from ...models.reset_organization_settings_response_404 import ResetOrganizationSettingsResponse404
from ...models.reset_organization_settings_response_422 import ResetOrganizationSettingsResponse422
from ...models.reset_organization_settings_response_429 import ResetOrganizationSettingsResponse429
from ...models.reset_organization_settings_response_500 import ResetOrganizationSettingsResponse500
from ...models.reset_organization_settings_response_503 import ResetOrganizationSettingsResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: ResetOrganizationSettingsBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organization-settings/reset",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ResetOrganizationSettingsResponse200
    | ResetOrganizationSettingsResponse400
    | ResetOrganizationSettingsResponse401
    | ResetOrganizationSettingsResponse402
    | ResetOrganizationSettingsResponse403
    | ResetOrganizationSettingsResponse404
    | ResetOrganizationSettingsResponse422
    | ResetOrganizationSettingsResponse429
    | ResetOrganizationSettingsResponse500
    | ResetOrganizationSettingsResponse503
    | None
):
    if response.status_code == 200:
        response_200 = ResetOrganizationSettingsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ResetOrganizationSettingsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ResetOrganizationSettingsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ResetOrganizationSettingsResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ResetOrganizationSettingsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ResetOrganizationSettingsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ResetOrganizationSettingsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ResetOrganizationSettingsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ResetOrganizationSettingsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ResetOrganizationSettingsResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ResetOrganizationSettingsResponse200
    | ResetOrganizationSettingsResponse400
    | ResetOrganizationSettingsResponse401
    | ResetOrganizationSettingsResponse402
    | ResetOrganizationSettingsResponse403
    | ResetOrganizationSettingsResponse404
    | ResetOrganizationSettingsResponse422
    | ResetOrganizationSettingsResponse429
    | ResetOrganizationSettingsResponse500
    | ResetOrganizationSettingsResponse503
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
    body: ResetOrganizationSettingsBody,
) -> Response[
    ResetOrganizationSettingsResponse200
    | ResetOrganizationSettingsResponse400
    | ResetOrganizationSettingsResponse401
    | ResetOrganizationSettingsResponse402
    | ResetOrganizationSettingsResponse403
    | ResetOrganizationSettingsResponse404
    | ResetOrganizationSettingsResponse422
    | ResetOrganizationSettingsResponse429
    | ResetOrganizationSettingsResponse500
    | ResetOrganizationSettingsResponse503
]:
    """Reset organization settings

     Puts every one of your organization's settings back to its default value and returns your current
    value for every setting. GET /v1/organization-settings/definitions lists the settings and their
    defaults.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ResetOrganizationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ResetOrganizationSettingsResponse200 | ResetOrganizationSettingsResponse400 | ResetOrganizationSettingsResponse401 | ResetOrganizationSettingsResponse402 | ResetOrganizationSettingsResponse403 | ResetOrganizationSettingsResponse404 | ResetOrganizationSettingsResponse422 | ResetOrganizationSettingsResponse429 | ResetOrganizationSettingsResponse500 | ResetOrganizationSettingsResponse503]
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
    client: AuthenticatedClient | Client,
    body: ResetOrganizationSettingsBody,
) -> (
    ResetOrganizationSettingsResponse200
    | ResetOrganizationSettingsResponse400
    | ResetOrganizationSettingsResponse401
    | ResetOrganizationSettingsResponse402
    | ResetOrganizationSettingsResponse403
    | ResetOrganizationSettingsResponse404
    | ResetOrganizationSettingsResponse422
    | ResetOrganizationSettingsResponse429
    | ResetOrganizationSettingsResponse500
    | ResetOrganizationSettingsResponse503
    | None
):
    """Reset organization settings

     Puts every one of your organization's settings back to its default value and returns your current
    value for every setting. GET /v1/organization-settings/definitions lists the settings and their
    defaults.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ResetOrganizationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ResetOrganizationSettingsResponse200 | ResetOrganizationSettingsResponse400 | ResetOrganizationSettingsResponse401 | ResetOrganizationSettingsResponse402 | ResetOrganizationSettingsResponse403 | ResetOrganizationSettingsResponse404 | ResetOrganizationSettingsResponse422 | ResetOrganizationSettingsResponse429 | ResetOrganizationSettingsResponse500 | ResetOrganizationSettingsResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResetOrganizationSettingsBody,
) -> Response[
    ResetOrganizationSettingsResponse200
    | ResetOrganizationSettingsResponse400
    | ResetOrganizationSettingsResponse401
    | ResetOrganizationSettingsResponse402
    | ResetOrganizationSettingsResponse403
    | ResetOrganizationSettingsResponse404
    | ResetOrganizationSettingsResponse422
    | ResetOrganizationSettingsResponse429
    | ResetOrganizationSettingsResponse500
    | ResetOrganizationSettingsResponse503
]:
    """Reset organization settings

     Puts every one of your organization's settings back to its default value and returns your current
    value for every setting. GET /v1/organization-settings/definitions lists the settings and their
    defaults.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ResetOrganizationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ResetOrganizationSettingsResponse200 | ResetOrganizationSettingsResponse400 | ResetOrganizationSettingsResponse401 | ResetOrganizationSettingsResponse402 | ResetOrganizationSettingsResponse403 | ResetOrganizationSettingsResponse404 | ResetOrganizationSettingsResponse422 | ResetOrganizationSettingsResponse429 | ResetOrganizationSettingsResponse500 | ResetOrganizationSettingsResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ResetOrganizationSettingsBody,
) -> (
    ResetOrganizationSettingsResponse200
    | ResetOrganizationSettingsResponse400
    | ResetOrganizationSettingsResponse401
    | ResetOrganizationSettingsResponse402
    | ResetOrganizationSettingsResponse403
    | ResetOrganizationSettingsResponse404
    | ResetOrganizationSettingsResponse422
    | ResetOrganizationSettingsResponse429
    | ResetOrganizationSettingsResponse500
    | ResetOrganizationSettingsResponse503
    | None
):
    """Reset organization settings

     Puts every one of your organization's settings back to its default value and returns your current
    value for every setting. GET /v1/organization-settings/definitions lists the settings and their
    defaults.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ResetOrganizationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ResetOrganizationSettingsResponse200 | ResetOrganizationSettingsResponse400 | ResetOrganizationSettingsResponse401 | ResetOrganizationSettingsResponse402 | ResetOrganizationSettingsResponse403 | ResetOrganizationSettingsResponse404 | ResetOrganizationSettingsResponse422 | ResetOrganizationSettingsResponse429 | ResetOrganizationSettingsResponse500 | ResetOrganizationSettingsResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
