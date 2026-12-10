from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_to_do_not_contact_list_body import AddToDoNotContactListBody
from ...models.add_to_do_not_contact_list_response_200 import AddToDoNotContactListResponse200
from ...models.add_to_do_not_contact_list_response_400 import AddToDoNotContactListResponse400
from ...models.add_to_do_not_contact_list_response_401 import AddToDoNotContactListResponse401
from ...models.add_to_do_not_contact_list_response_402 import AddToDoNotContactListResponse402
from ...models.add_to_do_not_contact_list_response_403 import AddToDoNotContactListResponse403
from ...models.add_to_do_not_contact_list_response_404 import AddToDoNotContactListResponse404
from ...models.add_to_do_not_contact_list_response_422 import AddToDoNotContactListResponse422
from ...models.add_to_do_not_contact_list_response_429 import AddToDoNotContactListResponse429
from ...models.add_to_do_not_contact_list_response_500 import AddToDoNotContactListResponse500
from ...models.add_to_do_not_contact_list_response_503 import AddToDoNotContactListResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: AddToDoNotContactListBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/exclusions/do-not-contact/add",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    AddToDoNotContactListResponse200
    | AddToDoNotContactListResponse400
    | AddToDoNotContactListResponse401
    | AddToDoNotContactListResponse402
    | AddToDoNotContactListResponse403
    | AddToDoNotContactListResponse404
    | AddToDoNotContactListResponse422
    | AddToDoNotContactListResponse429
    | AddToDoNotContactListResponse500
    | AddToDoNotContactListResponse503
    | None
):
    if response.status_code == 200:
        response_200 = AddToDoNotContactListResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = AddToDoNotContactListResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = AddToDoNotContactListResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = AddToDoNotContactListResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = AddToDoNotContactListResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = AddToDoNotContactListResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = AddToDoNotContactListResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = AddToDoNotContactListResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = AddToDoNotContactListResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = AddToDoNotContactListResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    AddToDoNotContactListResponse200
    | AddToDoNotContactListResponse400
    | AddToDoNotContactListResponse401
    | AddToDoNotContactListResponse402
    | AddToDoNotContactListResponse403
    | AddToDoNotContactListResponse404
    | AddToDoNotContactListResponse422
    | AddToDoNotContactListResponse429
    | AddToDoNotContactListResponse500
    | AddToDoNotContactListResponse503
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
    body: AddToDoNotContactListBody,
) -> Response[
    AddToDoNotContactListResponse200
    | AddToDoNotContactListResponse400
    | AddToDoNotContactListResponse401
    | AddToDoNotContactListResponse402
    | AddToDoNotContactListResponse403
    | AddToDoNotContactListResponse404
    | AddToDoNotContactListResponse422
    | AddToDoNotContactListResponse429
    | AddToDoNotContactListResponse500
    | AddToDoNotContactListResponse503
]:
    """Add people to your do-not-contact list

     Add up to 100 people to your organization's do-not-contact list. People on the list are left out of
    what your organization gets back from Fiber.

    The response is one result per entry, in the same order, each tagged `added`, `already_present`, or
    `rejected`.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (AddToDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddToDoNotContactListResponse200 | AddToDoNotContactListResponse400 | AddToDoNotContactListResponse401 | AddToDoNotContactListResponse402 | AddToDoNotContactListResponse403 | AddToDoNotContactListResponse404 | AddToDoNotContactListResponse422 | AddToDoNotContactListResponse429 | AddToDoNotContactListResponse500 | AddToDoNotContactListResponse503]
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
    body: AddToDoNotContactListBody,
) -> (
    AddToDoNotContactListResponse200
    | AddToDoNotContactListResponse400
    | AddToDoNotContactListResponse401
    | AddToDoNotContactListResponse402
    | AddToDoNotContactListResponse403
    | AddToDoNotContactListResponse404
    | AddToDoNotContactListResponse422
    | AddToDoNotContactListResponse429
    | AddToDoNotContactListResponse500
    | AddToDoNotContactListResponse503
    | None
):
    """Add people to your do-not-contact list

     Add up to 100 people to your organization's do-not-contact list. People on the list are left out of
    what your organization gets back from Fiber.

    The response is one result per entry, in the same order, each tagged `added`, `already_present`, or
    `rejected`.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (AddToDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddToDoNotContactListResponse200 | AddToDoNotContactListResponse400 | AddToDoNotContactListResponse401 | AddToDoNotContactListResponse402 | AddToDoNotContactListResponse403 | AddToDoNotContactListResponse404 | AddToDoNotContactListResponse422 | AddToDoNotContactListResponse429 | AddToDoNotContactListResponse500 | AddToDoNotContactListResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddToDoNotContactListBody,
) -> Response[
    AddToDoNotContactListResponse200
    | AddToDoNotContactListResponse400
    | AddToDoNotContactListResponse401
    | AddToDoNotContactListResponse402
    | AddToDoNotContactListResponse403
    | AddToDoNotContactListResponse404
    | AddToDoNotContactListResponse422
    | AddToDoNotContactListResponse429
    | AddToDoNotContactListResponse500
    | AddToDoNotContactListResponse503
]:
    """Add people to your do-not-contact list

     Add up to 100 people to your organization's do-not-contact list. People on the list are left out of
    what your organization gets back from Fiber.

    The response is one result per entry, in the same order, each tagged `added`, `already_present`, or
    `rejected`.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (AddToDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddToDoNotContactListResponse200 | AddToDoNotContactListResponse400 | AddToDoNotContactListResponse401 | AddToDoNotContactListResponse402 | AddToDoNotContactListResponse403 | AddToDoNotContactListResponse404 | AddToDoNotContactListResponse422 | AddToDoNotContactListResponse429 | AddToDoNotContactListResponse500 | AddToDoNotContactListResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AddToDoNotContactListBody,
) -> (
    AddToDoNotContactListResponse200
    | AddToDoNotContactListResponse400
    | AddToDoNotContactListResponse401
    | AddToDoNotContactListResponse402
    | AddToDoNotContactListResponse403
    | AddToDoNotContactListResponse404
    | AddToDoNotContactListResponse422
    | AddToDoNotContactListResponse429
    | AddToDoNotContactListResponse500
    | AddToDoNotContactListResponse503
    | None
):
    """Add people to your do-not-contact list

     Add up to 100 people to your organization's do-not-contact list. People on the list are left out of
    what your organization gets back from Fiber.

    The response is one result per entry, in the same order, each tagged `added`, `already_present`, or
    `rejected`.

    <span>⚡ <strong>Rate limit:</strong> 120 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        body (AddToDoNotContactListBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddToDoNotContactListResponse200 | AddToDoNotContactListResponse400 | AddToDoNotContactListResponse401 | AddToDoNotContactListResponse402 | AddToDoNotContactListResponse403 | AddToDoNotContactListResponse404 | AddToDoNotContactListResponse422 | AddToDoNotContactListResponse429 | AddToDoNotContactListResponse500 | AddToDoNotContactListResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
