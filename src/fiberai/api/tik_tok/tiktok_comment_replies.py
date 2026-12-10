from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tiktok_comment_replies_body import TiktokCommentRepliesBody
from ...models.tiktok_comment_replies_response_200 import TiktokCommentRepliesResponse200
from ...models.tiktok_comment_replies_response_400 import TiktokCommentRepliesResponse400
from ...models.tiktok_comment_replies_response_401 import TiktokCommentRepliesResponse401
from ...models.tiktok_comment_replies_response_402 import TiktokCommentRepliesResponse402
from ...models.tiktok_comment_replies_response_403 import TiktokCommentRepliesResponse403
from ...models.tiktok_comment_replies_response_404 import TiktokCommentRepliesResponse404
from ...models.tiktok_comment_replies_response_422 import TiktokCommentRepliesResponse422
from ...models.tiktok_comment_replies_response_429 import TiktokCommentRepliesResponse429
from ...models.tiktok_comment_replies_response_500 import TiktokCommentRepliesResponse500
from ...models.tiktok_comment_replies_response_503 import TiktokCommentRepliesResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: TiktokCommentRepliesBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/tiktok/comment-replies",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    TiktokCommentRepliesResponse200
    | TiktokCommentRepliesResponse400
    | TiktokCommentRepliesResponse401
    | TiktokCommentRepliesResponse402
    | TiktokCommentRepliesResponse403
    | TiktokCommentRepliesResponse404
    | TiktokCommentRepliesResponse422
    | TiktokCommentRepliesResponse429
    | TiktokCommentRepliesResponse500
    | TiktokCommentRepliesResponse503
    | None
):
    if response.status_code == 200:
        response_200 = TiktokCommentRepliesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = TiktokCommentRepliesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = TiktokCommentRepliesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = TiktokCommentRepliesResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = TiktokCommentRepliesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = TiktokCommentRepliesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = TiktokCommentRepliesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = TiktokCommentRepliesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = TiktokCommentRepliesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = TiktokCommentRepliesResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    TiktokCommentRepliesResponse200
    | TiktokCommentRepliesResponse400
    | TiktokCommentRepliesResponse401
    | TiktokCommentRepliesResponse402
    | TiktokCommentRepliesResponse403
    | TiktokCommentRepliesResponse404
    | TiktokCommentRepliesResponse422
    | TiktokCommentRepliesResponse429
    | TiktokCommentRepliesResponse500
    | TiktokCommentRepliesResponse503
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
    body: TiktokCommentRepliesBody,
) -> Response[
    TiktokCommentRepliesResponse200
    | TiktokCommentRepliesResponse400
    | TiktokCommentRepliesResponse401
    | TiktokCommentRepliesResponse402
    | TiktokCommentRepliesResponse403
    | TiktokCommentRepliesResponse404
    | TiktokCommentRepliesResponse422
    | TiktokCommentRepliesResponse429
    | TiktokCommentRepliesResponse500
    | TiktokCommentRepliesResponse503
]:
    """Fetch TikTok comment replies

     Fetches replies to a TikTok comment. Returns a paginated list of replies. Use the `nextPageToken`
    field from the response to retrieve subsequent pages.

    <span>⚡ <strong>Rate limit:</strong> 300 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> 2 credits per page of results&nbsp;<span title="Pricing shown is
    default pricing. Actual pricing may vary.">ⓘ</span></span>

    <span>⏱ <strong>Recommended timeout:</strong> 1 minute&nbsp;<span title="Recommended timeout: set
    your HTTP client timeout to at least 1 minute for this endpoint.">ⓘ</span></span>

    Args:
        body (TiktokCommentRepliesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TiktokCommentRepliesResponse200 | TiktokCommentRepliesResponse400 | TiktokCommentRepliesResponse401 | TiktokCommentRepliesResponse402 | TiktokCommentRepliesResponse403 | TiktokCommentRepliesResponse404 | TiktokCommentRepliesResponse422 | TiktokCommentRepliesResponse429 | TiktokCommentRepliesResponse500 | TiktokCommentRepliesResponse503]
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
    body: TiktokCommentRepliesBody,
) -> (
    TiktokCommentRepliesResponse200
    | TiktokCommentRepliesResponse400
    | TiktokCommentRepliesResponse401
    | TiktokCommentRepliesResponse402
    | TiktokCommentRepliesResponse403
    | TiktokCommentRepliesResponse404
    | TiktokCommentRepliesResponse422
    | TiktokCommentRepliesResponse429
    | TiktokCommentRepliesResponse500
    | TiktokCommentRepliesResponse503
    | None
):
    """Fetch TikTok comment replies

     Fetches replies to a TikTok comment. Returns a paginated list of replies. Use the `nextPageToken`
    field from the response to retrieve subsequent pages.

    <span>⚡ <strong>Rate limit:</strong> 300 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> 2 credits per page of results&nbsp;<span title="Pricing shown is
    default pricing. Actual pricing may vary.">ⓘ</span></span>

    <span>⏱ <strong>Recommended timeout:</strong> 1 minute&nbsp;<span title="Recommended timeout: set
    your HTTP client timeout to at least 1 minute for this endpoint.">ⓘ</span></span>

    Args:
        body (TiktokCommentRepliesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TiktokCommentRepliesResponse200 | TiktokCommentRepliesResponse400 | TiktokCommentRepliesResponse401 | TiktokCommentRepliesResponse402 | TiktokCommentRepliesResponse403 | TiktokCommentRepliesResponse404 | TiktokCommentRepliesResponse422 | TiktokCommentRepliesResponse429 | TiktokCommentRepliesResponse500 | TiktokCommentRepliesResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TiktokCommentRepliesBody,
) -> Response[
    TiktokCommentRepliesResponse200
    | TiktokCommentRepliesResponse400
    | TiktokCommentRepliesResponse401
    | TiktokCommentRepliesResponse402
    | TiktokCommentRepliesResponse403
    | TiktokCommentRepliesResponse404
    | TiktokCommentRepliesResponse422
    | TiktokCommentRepliesResponse429
    | TiktokCommentRepliesResponse500
    | TiktokCommentRepliesResponse503
]:
    """Fetch TikTok comment replies

     Fetches replies to a TikTok comment. Returns a paginated list of replies. Use the `nextPageToken`
    field from the response to retrieve subsequent pages.

    <span>⚡ <strong>Rate limit:</strong> 300 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> 2 credits per page of results&nbsp;<span title="Pricing shown is
    default pricing. Actual pricing may vary.">ⓘ</span></span>

    <span>⏱ <strong>Recommended timeout:</strong> 1 minute&nbsp;<span title="Recommended timeout: set
    your HTTP client timeout to at least 1 minute for this endpoint.">ⓘ</span></span>

    Args:
        body (TiktokCommentRepliesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TiktokCommentRepliesResponse200 | TiktokCommentRepliesResponse400 | TiktokCommentRepliesResponse401 | TiktokCommentRepliesResponse402 | TiktokCommentRepliesResponse403 | TiktokCommentRepliesResponse404 | TiktokCommentRepliesResponse422 | TiktokCommentRepliesResponse429 | TiktokCommentRepliesResponse500 | TiktokCommentRepliesResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TiktokCommentRepliesBody,
) -> (
    TiktokCommentRepliesResponse200
    | TiktokCommentRepliesResponse400
    | TiktokCommentRepliesResponse401
    | TiktokCommentRepliesResponse402
    | TiktokCommentRepliesResponse403
    | TiktokCommentRepliesResponse404
    | TiktokCommentRepliesResponse422
    | TiktokCommentRepliesResponse429
    | TiktokCommentRepliesResponse500
    | TiktokCommentRepliesResponse503
    | None
):
    """Fetch TikTok comment replies

     Fetches replies to a TikTok comment. Returns a paginated list of replies. Use the `nextPageToken`
    field from the response to retrieve subsequent pages.

    <span>⚡ <strong>Rate limit:</strong> 300 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> 2 credits per page of results&nbsp;<span title="Pricing shown is
    default pricing. Actual pricing may vary.">ⓘ</span></span>

    <span>⏱ <strong>Recommended timeout:</strong> 1 minute&nbsp;<span title="Recommended timeout: set
    your HTTP client timeout to at least 1 minute for this endpoint.">ⓘ</span></span>

    Args:
        body (TiktokCommentRepliesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TiktokCommentRepliesResponse200 | TiktokCommentRepliesResponse400 | TiktokCommentRepliesResponse401 | TiktokCommentRepliesResponse402 | TiktokCommentRepliesResponse403 | TiktokCommentRepliesResponse404 | TiktokCommentRepliesResponse422 | TiktokCommentRepliesResponse429 | TiktokCommentRepliesResponse500 | TiktokCommentRepliesResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
