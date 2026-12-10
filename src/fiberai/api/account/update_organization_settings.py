from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_organization_settings_body import UpdateOrganizationSettingsBody
from ...models.update_organization_settings_response_200 import UpdateOrganizationSettingsResponse200
from ...models.update_organization_settings_response_400 import UpdateOrganizationSettingsResponse400
from ...models.update_organization_settings_response_401 import UpdateOrganizationSettingsResponse401
from ...models.update_organization_settings_response_402 import UpdateOrganizationSettingsResponse402
from ...models.update_organization_settings_response_403 import UpdateOrganizationSettingsResponse403
from ...models.update_organization_settings_response_404 import UpdateOrganizationSettingsResponse404
from ...models.update_organization_settings_response_422 import UpdateOrganizationSettingsResponse422
from ...models.update_organization_settings_response_429 import UpdateOrganizationSettingsResponse429
from ...models.update_organization_settings_response_500 import UpdateOrganizationSettingsResponse500
from ...models.update_organization_settings_response_503 import UpdateOrganizationSettingsResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: UpdateOrganizationSettingsBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organization-settings/update",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    UpdateOrganizationSettingsResponse200
    | UpdateOrganizationSettingsResponse400
    | UpdateOrganizationSettingsResponse401
    | UpdateOrganizationSettingsResponse402
    | UpdateOrganizationSettingsResponse403
    | UpdateOrganizationSettingsResponse404
    | UpdateOrganizationSettingsResponse422
    | UpdateOrganizationSettingsResponse429
    | UpdateOrganizationSettingsResponse500
    | UpdateOrganizationSettingsResponse503
    | None
):
    if response.status_code == 200:
        response_200 = UpdateOrganizationSettingsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = UpdateOrganizationSettingsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = UpdateOrganizationSettingsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = UpdateOrganizationSettingsResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = UpdateOrganizationSettingsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = UpdateOrganizationSettingsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = UpdateOrganizationSettingsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = UpdateOrganizationSettingsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = UpdateOrganizationSettingsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = UpdateOrganizationSettingsResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    UpdateOrganizationSettingsResponse200
    | UpdateOrganizationSettingsResponse400
    | UpdateOrganizationSettingsResponse401
    | UpdateOrganizationSettingsResponse402
    | UpdateOrganizationSettingsResponse403
    | UpdateOrganizationSettingsResponse404
    | UpdateOrganizationSettingsResponse422
    | UpdateOrganizationSettingsResponse429
    | UpdateOrganizationSettingsResponse500
    | UpdateOrganizationSettingsResponse503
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
    body: UpdateOrganizationSettingsBody,
) -> Response[
    UpdateOrganizationSettingsResponse200
    | UpdateOrganizationSettingsResponse400
    | UpdateOrganizationSettingsResponse401
    | UpdateOrganizationSettingsResponse402
    | UpdateOrganizationSettingsResponse403
    | UpdateOrganizationSettingsResponse404
    | UpdateOrganizationSettingsResponse422
    | UpdateOrganizationSettingsResponse429
    | UpdateOrganizationSettingsResponse500
    | UpdateOrganizationSettingsResponse503
]:
    """Update organization settings

     Changes the settings you send and returns your current value for every setting. Settings you leave
    out keep their current value. GET /v1/organization-settings/definitions lists the settings and their
    defaults.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (UpdateOrganizationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateOrganizationSettingsResponse200 | UpdateOrganizationSettingsResponse400 | UpdateOrganizationSettingsResponse401 | UpdateOrganizationSettingsResponse402 | UpdateOrganizationSettingsResponse403 | UpdateOrganizationSettingsResponse404 | UpdateOrganizationSettingsResponse422 | UpdateOrganizationSettingsResponse429 | UpdateOrganizationSettingsResponse500 | UpdateOrganizationSettingsResponse503]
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
    body: UpdateOrganizationSettingsBody,
) -> (
    UpdateOrganizationSettingsResponse200
    | UpdateOrganizationSettingsResponse400
    | UpdateOrganizationSettingsResponse401
    | UpdateOrganizationSettingsResponse402
    | UpdateOrganizationSettingsResponse403
    | UpdateOrganizationSettingsResponse404
    | UpdateOrganizationSettingsResponse422
    | UpdateOrganizationSettingsResponse429
    | UpdateOrganizationSettingsResponse500
    | UpdateOrganizationSettingsResponse503
    | None
):
    """Update organization settings

     Changes the settings you send and returns your current value for every setting. Settings you leave
    out keep their current value. GET /v1/organization-settings/definitions lists the settings and their
    defaults.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (UpdateOrganizationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateOrganizationSettingsResponse200 | UpdateOrganizationSettingsResponse400 | UpdateOrganizationSettingsResponse401 | UpdateOrganizationSettingsResponse402 | UpdateOrganizationSettingsResponse403 | UpdateOrganizationSettingsResponse404 | UpdateOrganizationSettingsResponse422 | UpdateOrganizationSettingsResponse429 | UpdateOrganizationSettingsResponse500 | UpdateOrganizationSettingsResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateOrganizationSettingsBody,
) -> Response[
    UpdateOrganizationSettingsResponse200
    | UpdateOrganizationSettingsResponse400
    | UpdateOrganizationSettingsResponse401
    | UpdateOrganizationSettingsResponse402
    | UpdateOrganizationSettingsResponse403
    | UpdateOrganizationSettingsResponse404
    | UpdateOrganizationSettingsResponse422
    | UpdateOrganizationSettingsResponse429
    | UpdateOrganizationSettingsResponse500
    | UpdateOrganizationSettingsResponse503
]:
    """Update organization settings

     Changes the settings you send and returns your current value for every setting. Settings you leave
    out keep their current value. GET /v1/organization-settings/definitions lists the settings and their
    defaults.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (UpdateOrganizationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateOrganizationSettingsResponse200 | UpdateOrganizationSettingsResponse400 | UpdateOrganizationSettingsResponse401 | UpdateOrganizationSettingsResponse402 | UpdateOrganizationSettingsResponse403 | UpdateOrganizationSettingsResponse404 | UpdateOrganizationSettingsResponse422 | UpdateOrganizationSettingsResponse429 | UpdateOrganizationSettingsResponse500 | UpdateOrganizationSettingsResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateOrganizationSettingsBody,
) -> (
    UpdateOrganizationSettingsResponse200
    | UpdateOrganizationSettingsResponse400
    | UpdateOrganizationSettingsResponse401
    | UpdateOrganizationSettingsResponse402
    | UpdateOrganizationSettingsResponse403
    | UpdateOrganizationSettingsResponse404
    | UpdateOrganizationSettingsResponse422
    | UpdateOrganizationSettingsResponse429
    | UpdateOrganizationSettingsResponse500
    | UpdateOrganizationSettingsResponse503
    | None
):
    """Update organization settings

     Changes the settings you send and returns your current value for every setting. Settings you leave
    out keep their current value. GET /v1/organization-settings/definitions lists the settings and their
    defaults.

    <span>⚡ <strong>Rate limit:</strong> 60 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (UpdateOrganizationSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateOrganizationSettingsResponse200 | UpdateOrganizationSettingsResponse400 | UpdateOrganizationSettingsResponse401 | UpdateOrganizationSettingsResponse402 | UpdateOrganizationSettingsResponse403 | UpdateOrganizationSettingsResponse404 | UpdateOrganizationSettingsResponse422 | UpdateOrganizationSettingsResponse429 | UpdateOrganizationSettingsResponse500 | UpdateOrganizationSettingsResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
