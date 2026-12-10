from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.clear_do_not_contact_list_body import ClearDoNotContactListBody
from ...models.clear_do_not_contact_list_response_200 import ClearDoNotContactListResponse200
from ...models.clear_do_not_contact_list_response_400 import ClearDoNotContactListResponse400
from ...models.clear_do_not_contact_list_response_401 import ClearDoNotContactListResponse401
from ...models.clear_do_not_contact_list_response_402 import ClearDoNotContactListResponse402
from ...models.clear_do_not_contact_list_response_403 import ClearDoNotContactListResponse403
from ...models.clear_do_not_contact_list_response_404 import ClearDoNotContactListResponse404
from ...models.clear_do_not_contact_list_response_422 import ClearDoNotContactListResponse422
from ...models.clear_do_not_contact_list_response_429 import ClearDoNotContactListResponse429
from ...models.clear_do_not_contact_list_response_500 import ClearDoNotContactListResponse500
from ...models.clear_do_not_contact_list_response_503 import ClearDoNotContactListResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: ClearDoNotContactListBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/exclusions/do-not-contact/clear",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ClearDoNotContactListResponse200
    | ClearDoNotContactListResponse400
    | ClearDoNotContactListResponse401
    | ClearDoNotContactListResponse402
    | ClearDoNotContactListResponse403
    | ClearDoNotContactListResponse404
    | ClearDoNotContactListResponse422
    | ClearDoNotContactListResponse429
    | ClearDoNotContactListResponse500
    | ClearDoNotContactListResponse503
    | None
):
    if response.status_code == 200:
        response_200 = ClearDoNotContactListResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ClearDoNotContactListResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ClearDoNotContactListResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ClearDoNotContactListResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ClearDoNotContactListResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ClearDoNotContactListResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ClearDoNotContactListResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ClearDoNotContactListResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ClearDoNotContactListResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ClearDoNotContactListResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ClearDoNotContactListResponse200
    | ClearDoNotContactListResponse400
    | ClearDoNotContactListResponse401
    | ClearDoNotContactListResponse402
    | ClearDoNotContactListResponse403
    | ClearDoNotContactListResponse404
    | ClearDoNotContactListResponse422
    | ClearDoNotContactListResponse429
    | ClearDoNotContactListResponse500
    | ClearDoNotContactListResponse503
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
    body: ClearDoNotContactListBody,
) -> Response[
    ClearDoNotContactListResponse200
    | ClearDoNotContactListResponse400
    | ClearDoNotContactListResponse401
    | ClearDoNotContactListResponse402
    | ClearDoNotContactListResponse403
    | ClearDoNotContactListResponse404
    | ClearDoNotContactListResponse422
    | ClearDoNotContactListResponse429
    | ClearDoNotContactListResponse500
    | ClearDoNotContactListResponse503
]:
    """Clear your do-not-contact list

     Remove every entry from your organization's do-not-contact list. This cannot be undone.

    The response says how many entries were removed.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ClearDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClearDoNotContactListResponse200 | ClearDoNotContactListResponse400 | ClearDoNotContactListResponse401 | ClearDoNotContactListResponse402 | ClearDoNotContactListResponse403 | ClearDoNotContactListResponse404 | ClearDoNotContactListResponse422 | ClearDoNotContactListResponse429 | ClearDoNotContactListResponse500 | ClearDoNotContactListResponse503]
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
    body: ClearDoNotContactListBody,
) -> (
    ClearDoNotContactListResponse200
    | ClearDoNotContactListResponse400
    | ClearDoNotContactListResponse401
    | ClearDoNotContactListResponse402
    | ClearDoNotContactListResponse403
    | ClearDoNotContactListResponse404
    | ClearDoNotContactListResponse422
    | ClearDoNotContactListResponse429
    | ClearDoNotContactListResponse500
    | ClearDoNotContactListResponse503
    | None
):
    """Clear your do-not-contact list

     Remove every entry from your organization's do-not-contact list. This cannot be undone.

    The response says how many entries were removed.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ClearDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClearDoNotContactListResponse200 | ClearDoNotContactListResponse400 | ClearDoNotContactListResponse401 | ClearDoNotContactListResponse402 | ClearDoNotContactListResponse403 | ClearDoNotContactListResponse404 | ClearDoNotContactListResponse422 | ClearDoNotContactListResponse429 | ClearDoNotContactListResponse500 | ClearDoNotContactListResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClearDoNotContactListBody,
) -> Response[
    ClearDoNotContactListResponse200
    | ClearDoNotContactListResponse400
    | ClearDoNotContactListResponse401
    | ClearDoNotContactListResponse402
    | ClearDoNotContactListResponse403
    | ClearDoNotContactListResponse404
    | ClearDoNotContactListResponse422
    | ClearDoNotContactListResponse429
    | ClearDoNotContactListResponse500
    | ClearDoNotContactListResponse503
]:
    """Clear your do-not-contact list

     Remove every entry from your organization's do-not-contact list. This cannot be undone.

    The response says how many entries were removed.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ClearDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClearDoNotContactListResponse200 | ClearDoNotContactListResponse400 | ClearDoNotContactListResponse401 | ClearDoNotContactListResponse402 | ClearDoNotContactListResponse403 | ClearDoNotContactListResponse404 | ClearDoNotContactListResponse422 | ClearDoNotContactListResponse429 | ClearDoNotContactListResponse500 | ClearDoNotContactListResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ClearDoNotContactListBody,
) -> (
    ClearDoNotContactListResponse200
    | ClearDoNotContactListResponse400
    | ClearDoNotContactListResponse401
    | ClearDoNotContactListResponse402
    | ClearDoNotContactListResponse403
    | ClearDoNotContactListResponse404
    | ClearDoNotContactListResponse422
    | ClearDoNotContactListResponse429
    | ClearDoNotContactListResponse500
    | ClearDoNotContactListResponse503
    | None
):
    """Clear your do-not-contact list

     Remove every entry from your organization's do-not-contact list. This cannot be undone.

    The response says how many entries were removed.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ClearDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClearDoNotContactListResponse200 | ClearDoNotContactListResponse400 | ClearDoNotContactListResponse401 | ClearDoNotContactListResponse402 | ClearDoNotContactListResponse403 | ClearDoNotContactListResponse404 | ClearDoNotContactListResponse422 | ClearDoNotContactListResponse429 | ClearDoNotContactListResponse500 | ClearDoNotContactListResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
