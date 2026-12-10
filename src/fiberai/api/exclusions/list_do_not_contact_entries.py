from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_do_not_contact_entries_body import ListDoNotContactEntriesBody
from ...models.list_do_not_contact_entries_response_200 import ListDoNotContactEntriesResponse200
from ...models.list_do_not_contact_entries_response_400 import ListDoNotContactEntriesResponse400
from ...models.list_do_not_contact_entries_response_401 import ListDoNotContactEntriesResponse401
from ...models.list_do_not_contact_entries_response_402 import ListDoNotContactEntriesResponse402
from ...models.list_do_not_contact_entries_response_403 import ListDoNotContactEntriesResponse403
from ...models.list_do_not_contact_entries_response_404 import ListDoNotContactEntriesResponse404
from ...models.list_do_not_contact_entries_response_422 import ListDoNotContactEntriesResponse422
from ...models.list_do_not_contact_entries_response_429 import ListDoNotContactEntriesResponse429
from ...models.list_do_not_contact_entries_response_500 import ListDoNotContactEntriesResponse500
from ...models.list_do_not_contact_entries_response_503 import ListDoNotContactEntriesResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: ListDoNotContactEntriesBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/exclusions/do-not-contact/list",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ListDoNotContactEntriesResponse200
    | ListDoNotContactEntriesResponse400
    | ListDoNotContactEntriesResponse401
    | ListDoNotContactEntriesResponse402
    | ListDoNotContactEntriesResponse403
    | ListDoNotContactEntriesResponse404
    | ListDoNotContactEntriesResponse422
    | ListDoNotContactEntriesResponse429
    | ListDoNotContactEntriesResponse500
    | ListDoNotContactEntriesResponse503
    | None
):
    if response.status_code == 200:
        response_200 = ListDoNotContactEntriesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ListDoNotContactEntriesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ListDoNotContactEntriesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ListDoNotContactEntriesResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ListDoNotContactEntriesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ListDoNotContactEntriesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ListDoNotContactEntriesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ListDoNotContactEntriesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListDoNotContactEntriesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ListDoNotContactEntriesResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ListDoNotContactEntriesResponse200
    | ListDoNotContactEntriesResponse400
    | ListDoNotContactEntriesResponse401
    | ListDoNotContactEntriesResponse402
    | ListDoNotContactEntriesResponse403
    | ListDoNotContactEntriesResponse404
    | ListDoNotContactEntriesResponse422
    | ListDoNotContactEntriesResponse429
    | ListDoNotContactEntriesResponse500
    | ListDoNotContactEntriesResponse503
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
    body: ListDoNotContactEntriesBody,
) -> Response[
    ListDoNotContactEntriesResponse200
    | ListDoNotContactEntriesResponse400
    | ListDoNotContactEntriesResponse401
    | ListDoNotContactEntriesResponse402
    | ListDoNotContactEntriesResponse403
    | ListDoNotContactEntriesResponse404
    | ListDoNotContactEntriesResponse422
    | ListDoNotContactEntriesResponse429
    | ListDoNotContactEntriesResponse500
    | ListDoNotContactEntriesResponse503
]:
    """List your do-not-contact list

     List the entries on your organization's do-not-contact list, up to 1000 per page, oldest first.

    Each item is one email address, phone number or LinkedIn profile URL, with when it was added. Send
    `nextPageToken` from the response to get the next page; it is null on the last page.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ListDoNotContactEntriesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListDoNotContactEntriesResponse200 | ListDoNotContactEntriesResponse400 | ListDoNotContactEntriesResponse401 | ListDoNotContactEntriesResponse402 | ListDoNotContactEntriesResponse403 | ListDoNotContactEntriesResponse404 | ListDoNotContactEntriesResponse422 | ListDoNotContactEntriesResponse429 | ListDoNotContactEntriesResponse500 | ListDoNotContactEntriesResponse503]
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
    body: ListDoNotContactEntriesBody,
) -> (
    ListDoNotContactEntriesResponse200
    | ListDoNotContactEntriesResponse400
    | ListDoNotContactEntriesResponse401
    | ListDoNotContactEntriesResponse402
    | ListDoNotContactEntriesResponse403
    | ListDoNotContactEntriesResponse404
    | ListDoNotContactEntriesResponse422
    | ListDoNotContactEntriesResponse429
    | ListDoNotContactEntriesResponse500
    | ListDoNotContactEntriesResponse503
    | None
):
    """List your do-not-contact list

     List the entries on your organization's do-not-contact list, up to 1000 per page, oldest first.

    Each item is one email address, phone number or LinkedIn profile URL, with when it was added. Send
    `nextPageToken` from the response to get the next page; it is null on the last page.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ListDoNotContactEntriesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListDoNotContactEntriesResponse200 | ListDoNotContactEntriesResponse400 | ListDoNotContactEntriesResponse401 | ListDoNotContactEntriesResponse402 | ListDoNotContactEntriesResponse403 | ListDoNotContactEntriesResponse404 | ListDoNotContactEntriesResponse422 | ListDoNotContactEntriesResponse429 | ListDoNotContactEntriesResponse500 | ListDoNotContactEntriesResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ListDoNotContactEntriesBody,
) -> Response[
    ListDoNotContactEntriesResponse200
    | ListDoNotContactEntriesResponse400
    | ListDoNotContactEntriesResponse401
    | ListDoNotContactEntriesResponse402
    | ListDoNotContactEntriesResponse403
    | ListDoNotContactEntriesResponse404
    | ListDoNotContactEntriesResponse422
    | ListDoNotContactEntriesResponse429
    | ListDoNotContactEntriesResponse500
    | ListDoNotContactEntriesResponse503
]:
    """List your do-not-contact list

     List the entries on your organization's do-not-contact list, up to 1000 per page, oldest first.

    Each item is one email address, phone number or LinkedIn profile URL, with when it was added. Send
    `nextPageToken` from the response to get the next page; it is null on the last page.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ListDoNotContactEntriesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListDoNotContactEntriesResponse200 | ListDoNotContactEntriesResponse400 | ListDoNotContactEntriesResponse401 | ListDoNotContactEntriesResponse402 | ListDoNotContactEntriesResponse403 | ListDoNotContactEntriesResponse404 | ListDoNotContactEntriesResponse422 | ListDoNotContactEntriesResponse429 | ListDoNotContactEntriesResponse500 | ListDoNotContactEntriesResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ListDoNotContactEntriesBody,
) -> (
    ListDoNotContactEntriesResponse200
    | ListDoNotContactEntriesResponse400
    | ListDoNotContactEntriesResponse401
    | ListDoNotContactEntriesResponse402
    | ListDoNotContactEntriesResponse403
    | ListDoNotContactEntriesResponse404
    | ListDoNotContactEntriesResponse422
    | ListDoNotContactEntriesResponse429
    | ListDoNotContactEntriesResponse500
    | ListDoNotContactEntriesResponse503
    | None
):
    """List your do-not-contact list

     List the entries on your organization's do-not-contact list, up to 1000 per page, oldest first.

    Each item is one email address, phone number or LinkedIn profile URL, with when it was added. Send
    `nextPageToken` from the response to get the next page; it is null on the last page.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (ListDoNotContactEntriesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListDoNotContactEntriesResponse200 | ListDoNotContactEntriesResponse400 | ListDoNotContactEntriesResponse401 | ListDoNotContactEntriesResponse402 | ListDoNotContactEntriesResponse403 | ListDoNotContactEntriesResponse404 | ListDoNotContactEntriesResponse422 | ListDoNotContactEntriesResponse429 | ListDoNotContactEntriesResponse500 | ListDoNotContactEntriesResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
