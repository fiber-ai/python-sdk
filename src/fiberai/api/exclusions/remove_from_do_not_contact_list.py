from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.remove_from_do_not_contact_list_body import RemoveFromDoNotContactListBody
from ...models.remove_from_do_not_contact_list_response_200 import RemoveFromDoNotContactListResponse200
from ...models.remove_from_do_not_contact_list_response_400 import RemoveFromDoNotContactListResponse400
from ...models.remove_from_do_not_contact_list_response_401 import RemoveFromDoNotContactListResponse401
from ...models.remove_from_do_not_contact_list_response_402 import RemoveFromDoNotContactListResponse402
from ...models.remove_from_do_not_contact_list_response_403 import RemoveFromDoNotContactListResponse403
from ...models.remove_from_do_not_contact_list_response_404 import RemoveFromDoNotContactListResponse404
from ...models.remove_from_do_not_contact_list_response_422 import RemoveFromDoNotContactListResponse422
from ...models.remove_from_do_not_contact_list_response_429 import RemoveFromDoNotContactListResponse429
from ...models.remove_from_do_not_contact_list_response_500 import RemoveFromDoNotContactListResponse500
from ...models.remove_from_do_not_contact_list_response_503 import RemoveFromDoNotContactListResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: RemoveFromDoNotContactListBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/exclusions/do-not-contact/remove",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RemoveFromDoNotContactListResponse200
    | RemoveFromDoNotContactListResponse400
    | RemoveFromDoNotContactListResponse401
    | RemoveFromDoNotContactListResponse402
    | RemoveFromDoNotContactListResponse403
    | RemoveFromDoNotContactListResponse404
    | RemoveFromDoNotContactListResponse422
    | RemoveFromDoNotContactListResponse429
    | RemoveFromDoNotContactListResponse500
    | RemoveFromDoNotContactListResponse503
    | None
):
    if response.status_code == 200:
        response_200 = RemoveFromDoNotContactListResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RemoveFromDoNotContactListResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RemoveFromDoNotContactListResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = RemoveFromDoNotContactListResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = RemoveFromDoNotContactListResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RemoveFromDoNotContactListResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RemoveFromDoNotContactListResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RemoveFromDoNotContactListResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RemoveFromDoNotContactListResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = RemoveFromDoNotContactListResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RemoveFromDoNotContactListResponse200
    | RemoveFromDoNotContactListResponse400
    | RemoveFromDoNotContactListResponse401
    | RemoveFromDoNotContactListResponse402
    | RemoveFromDoNotContactListResponse403
    | RemoveFromDoNotContactListResponse404
    | RemoveFromDoNotContactListResponse422
    | RemoveFromDoNotContactListResponse429
    | RemoveFromDoNotContactListResponse500
    | RemoveFromDoNotContactListResponse503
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
    body: RemoveFromDoNotContactListBody,
) -> Response[
    RemoveFromDoNotContactListResponse200
    | RemoveFromDoNotContactListResponse400
    | RemoveFromDoNotContactListResponse401
    | RemoveFromDoNotContactListResponse402
    | RemoveFromDoNotContactListResponse403
    | RemoveFromDoNotContactListResponse404
    | RemoveFromDoNotContactListResponse422
    | RemoveFromDoNotContactListResponse429
    | RemoveFromDoNotContactListResponse500
    | RemoveFromDoNotContactListResponse503
]:
    """Remove people from your do-not-contact list

     Take up to 100 people off your organization's do-not-contact list.

    The response is one result per entry, in the same order, each tagged `removed`, `not_found`, or
    `rejected`.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (RemoveFromDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RemoveFromDoNotContactListResponse200 | RemoveFromDoNotContactListResponse400 | RemoveFromDoNotContactListResponse401 | RemoveFromDoNotContactListResponse402 | RemoveFromDoNotContactListResponse403 | RemoveFromDoNotContactListResponse404 | RemoveFromDoNotContactListResponse422 | RemoveFromDoNotContactListResponse429 | RemoveFromDoNotContactListResponse500 | RemoveFromDoNotContactListResponse503]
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
    body: RemoveFromDoNotContactListBody,
) -> (
    RemoveFromDoNotContactListResponse200
    | RemoveFromDoNotContactListResponse400
    | RemoveFromDoNotContactListResponse401
    | RemoveFromDoNotContactListResponse402
    | RemoveFromDoNotContactListResponse403
    | RemoveFromDoNotContactListResponse404
    | RemoveFromDoNotContactListResponse422
    | RemoveFromDoNotContactListResponse429
    | RemoveFromDoNotContactListResponse500
    | RemoveFromDoNotContactListResponse503
    | None
):
    """Remove people from your do-not-contact list

     Take up to 100 people off your organization's do-not-contact list.

    The response is one result per entry, in the same order, each tagged `removed`, `not_found`, or
    `rejected`.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (RemoveFromDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RemoveFromDoNotContactListResponse200 | RemoveFromDoNotContactListResponse400 | RemoveFromDoNotContactListResponse401 | RemoveFromDoNotContactListResponse402 | RemoveFromDoNotContactListResponse403 | RemoveFromDoNotContactListResponse404 | RemoveFromDoNotContactListResponse422 | RemoveFromDoNotContactListResponse429 | RemoveFromDoNotContactListResponse500 | RemoveFromDoNotContactListResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RemoveFromDoNotContactListBody,
) -> Response[
    RemoveFromDoNotContactListResponse200
    | RemoveFromDoNotContactListResponse400
    | RemoveFromDoNotContactListResponse401
    | RemoveFromDoNotContactListResponse402
    | RemoveFromDoNotContactListResponse403
    | RemoveFromDoNotContactListResponse404
    | RemoveFromDoNotContactListResponse422
    | RemoveFromDoNotContactListResponse429
    | RemoveFromDoNotContactListResponse500
    | RemoveFromDoNotContactListResponse503
]:
    """Remove people from your do-not-contact list

     Take up to 100 people off your organization's do-not-contact list.

    The response is one result per entry, in the same order, each tagged `removed`, `not_found`, or
    `rejected`.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (RemoveFromDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RemoveFromDoNotContactListResponse200 | RemoveFromDoNotContactListResponse400 | RemoveFromDoNotContactListResponse401 | RemoveFromDoNotContactListResponse402 | RemoveFromDoNotContactListResponse403 | RemoveFromDoNotContactListResponse404 | RemoveFromDoNotContactListResponse422 | RemoveFromDoNotContactListResponse429 | RemoveFromDoNotContactListResponse500 | RemoveFromDoNotContactListResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: RemoveFromDoNotContactListBody,
) -> (
    RemoveFromDoNotContactListResponse200
    | RemoveFromDoNotContactListResponse400
    | RemoveFromDoNotContactListResponse401
    | RemoveFromDoNotContactListResponse402
    | RemoveFromDoNotContactListResponse403
    | RemoveFromDoNotContactListResponse404
    | RemoveFromDoNotContactListResponse422
    | RemoveFromDoNotContactListResponse429
    | RemoveFromDoNotContactListResponse500
    | RemoveFromDoNotContactListResponse503
    | None
):
    """Remove people from your do-not-contact list

     Take up to 100 people off your organization's do-not-contact list.

    The response is one result per entry, in the same order, each tagged `removed`, `not_found`, or
    `rejected`.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (RemoveFromDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RemoveFromDoNotContactListResponse200 | RemoveFromDoNotContactListResponse400 | RemoveFromDoNotContactListResponse401 | RemoveFromDoNotContactListResponse402 | RemoveFromDoNotContactListResponse403 | RemoveFromDoNotContactListResponse404 | RemoveFromDoNotContactListResponse422 | RemoveFromDoNotContactListResponse429 | RemoveFromDoNotContactListResponse500 | RemoveFromDoNotContactListResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
