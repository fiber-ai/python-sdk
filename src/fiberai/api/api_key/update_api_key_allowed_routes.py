from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_api_key_allowed_routes_body import UpdateApiKeyAllowedRoutesBody
from ...models.update_api_key_allowed_routes_response_200 import UpdateApiKeyAllowedRoutesResponse200
from ...models.update_api_key_allowed_routes_response_400 import UpdateApiKeyAllowedRoutesResponse400
from ...models.update_api_key_allowed_routes_response_401 import UpdateApiKeyAllowedRoutesResponse401
from ...models.update_api_key_allowed_routes_response_402 import UpdateApiKeyAllowedRoutesResponse402
from ...models.update_api_key_allowed_routes_response_403 import UpdateApiKeyAllowedRoutesResponse403
from ...models.update_api_key_allowed_routes_response_404 import UpdateApiKeyAllowedRoutesResponse404
from ...models.update_api_key_allowed_routes_response_422 import UpdateApiKeyAllowedRoutesResponse422
from ...models.update_api_key_allowed_routes_response_429 import UpdateApiKeyAllowedRoutesResponse429
from ...models.update_api_key_allowed_routes_response_500 import UpdateApiKeyAllowedRoutesResponse500
from ...models.update_api_key_allowed_routes_response_503 import UpdateApiKeyAllowedRoutesResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: UpdateApiKeyAllowedRoutesBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/api-keys/allowed-routes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    UpdateApiKeyAllowedRoutesResponse200
    | UpdateApiKeyAllowedRoutesResponse400
    | UpdateApiKeyAllowedRoutesResponse401
    | UpdateApiKeyAllowedRoutesResponse402
    | UpdateApiKeyAllowedRoutesResponse403
    | UpdateApiKeyAllowedRoutesResponse404
    | UpdateApiKeyAllowedRoutesResponse422
    | UpdateApiKeyAllowedRoutesResponse429
    | UpdateApiKeyAllowedRoutesResponse500
    | UpdateApiKeyAllowedRoutesResponse503
    | None
):
    if response.status_code == 200:
        response_200 = UpdateApiKeyAllowedRoutesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = UpdateApiKeyAllowedRoutesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = UpdateApiKeyAllowedRoutesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = UpdateApiKeyAllowedRoutesResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = UpdateApiKeyAllowedRoutesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = UpdateApiKeyAllowedRoutesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = UpdateApiKeyAllowedRoutesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = UpdateApiKeyAllowedRoutesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = UpdateApiKeyAllowedRoutesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = UpdateApiKeyAllowedRoutesResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    UpdateApiKeyAllowedRoutesResponse200
    | UpdateApiKeyAllowedRoutesResponse400
    | UpdateApiKeyAllowedRoutesResponse401
    | UpdateApiKeyAllowedRoutesResponse402
    | UpdateApiKeyAllowedRoutesResponse403
    | UpdateApiKeyAllowedRoutesResponse404
    | UpdateApiKeyAllowedRoutesResponse422
    | UpdateApiKeyAllowedRoutesResponse429
    | UpdateApiKeyAllowedRoutesResponse500
    | UpdateApiKeyAllowedRoutesResponse503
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
    body: UpdateApiKeyAllowedRoutesBody,
) -> Response[
    UpdateApiKeyAllowedRoutesResponse200
    | UpdateApiKeyAllowedRoutesResponse400
    | UpdateApiKeyAllowedRoutesResponse401
    | UpdateApiKeyAllowedRoutesResponse402
    | UpdateApiKeyAllowedRoutesResponse403
    | UpdateApiKeyAllowedRoutesResponse404
    | UpdateApiKeyAllowedRoutesResponse422
    | UpdateApiKeyAllowedRoutesResponse429
    | UpdateApiKeyAllowedRoutesResponse500
    | UpdateApiKeyAllowedRoutesResponse503
]:
    """Update API key allowed endpoints

     Choose which endpoints an API key may call. Acts on the key that authenticates this request unless
    target is OTHER. Use set to give the key an exact list of endpoints, add or remove to change that
    list, or clear to let the key call every endpoint again. Paid and free endpoints can both be listed,
    so you can, for example, stop a key from buying credits or managing other keys. Calls to an endpoint
    that isn't on the list are rejected and never charged. Only a key that can call every endpoint can
    change these lists. A change can take up to 30 seconds to apply everywhere. First-time users: create
    your initial API key at https://app.fiber.ai or via POST /v1/account/send-otp + verify-otp. This
    endpoint manages keys once you have one.

    <span>⚡ <strong>Rate limit:</strong> 30 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (UpdateApiKeyAllowedRoutesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateApiKeyAllowedRoutesResponse200 | UpdateApiKeyAllowedRoutesResponse400 | UpdateApiKeyAllowedRoutesResponse401 | UpdateApiKeyAllowedRoutesResponse402 | UpdateApiKeyAllowedRoutesResponse403 | UpdateApiKeyAllowedRoutesResponse404 | UpdateApiKeyAllowedRoutesResponse422 | UpdateApiKeyAllowedRoutesResponse429 | UpdateApiKeyAllowedRoutesResponse500 | UpdateApiKeyAllowedRoutesResponse503]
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
    body: UpdateApiKeyAllowedRoutesBody,
) -> (
    UpdateApiKeyAllowedRoutesResponse200
    | UpdateApiKeyAllowedRoutesResponse400
    | UpdateApiKeyAllowedRoutesResponse401
    | UpdateApiKeyAllowedRoutesResponse402
    | UpdateApiKeyAllowedRoutesResponse403
    | UpdateApiKeyAllowedRoutesResponse404
    | UpdateApiKeyAllowedRoutesResponse422
    | UpdateApiKeyAllowedRoutesResponse429
    | UpdateApiKeyAllowedRoutesResponse500
    | UpdateApiKeyAllowedRoutesResponse503
    | None
):
    """Update API key allowed endpoints

     Choose which endpoints an API key may call. Acts on the key that authenticates this request unless
    target is OTHER. Use set to give the key an exact list of endpoints, add or remove to change that
    list, or clear to let the key call every endpoint again. Paid and free endpoints can both be listed,
    so you can, for example, stop a key from buying credits or managing other keys. Calls to an endpoint
    that isn't on the list are rejected and never charged. Only a key that can call every endpoint can
    change these lists. A change can take up to 30 seconds to apply everywhere. First-time users: create
    your initial API key at https://app.fiber.ai or via POST /v1/account/send-otp + verify-otp. This
    endpoint manages keys once you have one.

    <span>⚡ <strong>Rate limit:</strong> 30 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (UpdateApiKeyAllowedRoutesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateApiKeyAllowedRoutesResponse200 | UpdateApiKeyAllowedRoutesResponse400 | UpdateApiKeyAllowedRoutesResponse401 | UpdateApiKeyAllowedRoutesResponse402 | UpdateApiKeyAllowedRoutesResponse403 | UpdateApiKeyAllowedRoutesResponse404 | UpdateApiKeyAllowedRoutesResponse422 | UpdateApiKeyAllowedRoutesResponse429 | UpdateApiKeyAllowedRoutesResponse500 | UpdateApiKeyAllowedRoutesResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateApiKeyAllowedRoutesBody,
) -> Response[
    UpdateApiKeyAllowedRoutesResponse200
    | UpdateApiKeyAllowedRoutesResponse400
    | UpdateApiKeyAllowedRoutesResponse401
    | UpdateApiKeyAllowedRoutesResponse402
    | UpdateApiKeyAllowedRoutesResponse403
    | UpdateApiKeyAllowedRoutesResponse404
    | UpdateApiKeyAllowedRoutesResponse422
    | UpdateApiKeyAllowedRoutesResponse429
    | UpdateApiKeyAllowedRoutesResponse500
    | UpdateApiKeyAllowedRoutesResponse503
]:
    """Update API key allowed endpoints

     Choose which endpoints an API key may call. Acts on the key that authenticates this request unless
    target is OTHER. Use set to give the key an exact list of endpoints, add or remove to change that
    list, or clear to let the key call every endpoint again. Paid and free endpoints can both be listed,
    so you can, for example, stop a key from buying credits or managing other keys. Calls to an endpoint
    that isn't on the list are rejected and never charged. Only a key that can call every endpoint can
    change these lists. A change can take up to 30 seconds to apply everywhere. First-time users: create
    your initial API key at https://app.fiber.ai or via POST /v1/account/send-otp + verify-otp. This
    endpoint manages keys once you have one.

    <span>⚡ <strong>Rate limit:</strong> 30 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (UpdateApiKeyAllowedRoutesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateApiKeyAllowedRoutesResponse200 | UpdateApiKeyAllowedRoutesResponse400 | UpdateApiKeyAllowedRoutesResponse401 | UpdateApiKeyAllowedRoutesResponse402 | UpdateApiKeyAllowedRoutesResponse403 | UpdateApiKeyAllowedRoutesResponse404 | UpdateApiKeyAllowedRoutesResponse422 | UpdateApiKeyAllowedRoutesResponse429 | UpdateApiKeyAllowedRoutesResponse500 | UpdateApiKeyAllowedRoutesResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateApiKeyAllowedRoutesBody,
) -> (
    UpdateApiKeyAllowedRoutesResponse200
    | UpdateApiKeyAllowedRoutesResponse400
    | UpdateApiKeyAllowedRoutesResponse401
    | UpdateApiKeyAllowedRoutesResponse402
    | UpdateApiKeyAllowedRoutesResponse403
    | UpdateApiKeyAllowedRoutesResponse404
    | UpdateApiKeyAllowedRoutesResponse422
    | UpdateApiKeyAllowedRoutesResponse429
    | UpdateApiKeyAllowedRoutesResponse500
    | UpdateApiKeyAllowedRoutesResponse503
    | None
):
    """Update API key allowed endpoints

     Choose which endpoints an API key may call. Acts on the key that authenticates this request unless
    target is OTHER. Use set to give the key an exact list of endpoints, add or remove to change that
    list, or clear to let the key call every endpoint again. Paid and free endpoints can both be listed,
    so you can, for example, stop a key from buying credits or managing other keys. Calls to an endpoint
    that isn't on the list are rejected and never charged. Only a key that can call every endpoint can
    change these lists. A change can take up to 30 seconds to apply everywhere. First-time users: create
    your initial API key at https://app.fiber.ai or via POST /v1/account/send-otp + verify-otp. This
    endpoint manages keys once you have one.

    <span>⚡ <strong>Rate limit:</strong> 30 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (UpdateApiKeyAllowedRoutesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateApiKeyAllowedRoutesResponse200 | UpdateApiKeyAllowedRoutesResponse400 | UpdateApiKeyAllowedRoutesResponse401 | UpdateApiKeyAllowedRoutesResponse402 | UpdateApiKeyAllowedRoutesResponse403 | UpdateApiKeyAllowedRoutesResponse404 | UpdateApiKeyAllowedRoutesResponse422 | UpdateApiKeyAllowedRoutesResponse429 | UpdateApiKeyAllowedRoutesResponse500 | UpdateApiKeyAllowedRoutesResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
