from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.submit_bulk_reverse_email_lookup_body import SubmitBulkReverseEmailLookupBody
from ...models.submit_bulk_reverse_email_lookup_response_200 import SubmitBulkReverseEmailLookupResponse200
from ...models.submit_bulk_reverse_email_lookup_response_400 import SubmitBulkReverseEmailLookupResponse400
from ...models.submit_bulk_reverse_email_lookup_response_401 import SubmitBulkReverseEmailLookupResponse401
from ...models.submit_bulk_reverse_email_lookup_response_402 import SubmitBulkReverseEmailLookupResponse402
from ...models.submit_bulk_reverse_email_lookup_response_403 import SubmitBulkReverseEmailLookupResponse403
from ...models.submit_bulk_reverse_email_lookup_response_404 import SubmitBulkReverseEmailLookupResponse404
from ...models.submit_bulk_reverse_email_lookup_response_422 import SubmitBulkReverseEmailLookupResponse422
from ...models.submit_bulk_reverse_email_lookup_response_429 import SubmitBulkReverseEmailLookupResponse429
from ...models.submit_bulk_reverse_email_lookup_response_500 import SubmitBulkReverseEmailLookupResponse500
from ...models.submit_bulk_reverse_email_lookup_response_503 import SubmitBulkReverseEmailLookupResponse503
from ...types import Response


def _get_kwargs(
    *,
    body: SubmitBulkReverseEmailLookupBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/email-to-person/bulk/jobs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    SubmitBulkReverseEmailLookupResponse200
    | SubmitBulkReverseEmailLookupResponse400
    | SubmitBulkReverseEmailLookupResponse401
    | SubmitBulkReverseEmailLookupResponse402
    | SubmitBulkReverseEmailLookupResponse403
    | SubmitBulkReverseEmailLookupResponse404
    | SubmitBulkReverseEmailLookupResponse422
    | SubmitBulkReverseEmailLookupResponse429
    | SubmitBulkReverseEmailLookupResponse500
    | SubmitBulkReverseEmailLookupResponse503
    | None
):
    if response.status_code == 200:
        response_200 = SubmitBulkReverseEmailLookupResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = SubmitBulkReverseEmailLookupResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = SubmitBulkReverseEmailLookupResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = SubmitBulkReverseEmailLookupResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = SubmitBulkReverseEmailLookupResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = SubmitBulkReverseEmailLookupResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = SubmitBulkReverseEmailLookupResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = SubmitBulkReverseEmailLookupResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = SubmitBulkReverseEmailLookupResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = SubmitBulkReverseEmailLookupResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    SubmitBulkReverseEmailLookupResponse200
    | SubmitBulkReverseEmailLookupResponse400
    | SubmitBulkReverseEmailLookupResponse401
    | SubmitBulkReverseEmailLookupResponse402
    | SubmitBulkReverseEmailLookupResponse403
    | SubmitBulkReverseEmailLookupResponse404
    | SubmitBulkReverseEmailLookupResponse422
    | SubmitBulkReverseEmailLookupResponse429
    | SubmitBulkReverseEmailLookupResponse500
    | SubmitBulkReverseEmailLookupResponse503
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
    body: SubmitBulkReverseEmailLookupBody,
) -> Response[
    SubmitBulkReverseEmailLookupResponse200
    | SubmitBulkReverseEmailLookupResponse400
    | SubmitBulkReverseEmailLookupResponse401
    | SubmitBulkReverseEmailLookupResponse402
    | SubmitBulkReverseEmailLookupResponse403
    | SubmitBulkReverseEmailLookupResponse404
    | SubmitBulkReverseEmailLookupResponse422
    | SubmitBulkReverseEmailLookupResponse429
    | SubmitBulkReverseEmailLookupResponse500
    | SubmitBulkReverseEmailLookupResponse503
]:
    """Find people by email (bulk)

     Submits up to 1,000 email addresses to look up in the background, so you never wait on, or time out,
    a single request. Poll the job with the returned jobId; once it is completed or failed, the poll
    returns the results, one per submitted email in the order you sent them.
    Use this instead of the single lookup when you have many emails.

    <span>⚡ <strong>Rate limit:</strong> 30 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> 2 credits per email lookup, charged at submit; non-hits refunded and
    misses billed when the job finishes&nbsp;<span title="Pricing shown is default pricing. Actual
    pricing may vary.">ⓘ</span></span>

    Args:
        body (SubmitBulkReverseEmailLookupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubmitBulkReverseEmailLookupResponse200 | SubmitBulkReverseEmailLookupResponse400 | SubmitBulkReverseEmailLookupResponse401 | SubmitBulkReverseEmailLookupResponse402 | SubmitBulkReverseEmailLookupResponse403 | SubmitBulkReverseEmailLookupResponse404 | SubmitBulkReverseEmailLookupResponse422 | SubmitBulkReverseEmailLookupResponse429 | SubmitBulkReverseEmailLookupResponse500 | SubmitBulkReverseEmailLookupResponse503]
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
    body: SubmitBulkReverseEmailLookupBody,
) -> (
    SubmitBulkReverseEmailLookupResponse200
    | SubmitBulkReverseEmailLookupResponse400
    | SubmitBulkReverseEmailLookupResponse401
    | SubmitBulkReverseEmailLookupResponse402
    | SubmitBulkReverseEmailLookupResponse403
    | SubmitBulkReverseEmailLookupResponse404
    | SubmitBulkReverseEmailLookupResponse422
    | SubmitBulkReverseEmailLookupResponse429
    | SubmitBulkReverseEmailLookupResponse500
    | SubmitBulkReverseEmailLookupResponse503
    | None
):
    """Find people by email (bulk)

     Submits up to 1,000 email addresses to look up in the background, so you never wait on, or time out,
    a single request. Poll the job with the returned jobId; once it is completed or failed, the poll
    returns the results, one per submitted email in the order you sent them.
    Use this instead of the single lookup when you have many emails.

    <span>⚡ <strong>Rate limit:</strong> 30 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> 2 credits per email lookup, charged at submit; non-hits refunded and
    misses billed when the job finishes&nbsp;<span title="Pricing shown is default pricing. Actual
    pricing may vary.">ⓘ</span></span>

    Args:
        body (SubmitBulkReverseEmailLookupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubmitBulkReverseEmailLookupResponse200 | SubmitBulkReverseEmailLookupResponse400 | SubmitBulkReverseEmailLookupResponse401 | SubmitBulkReverseEmailLookupResponse402 | SubmitBulkReverseEmailLookupResponse403 | SubmitBulkReverseEmailLookupResponse404 | SubmitBulkReverseEmailLookupResponse422 | SubmitBulkReverseEmailLookupResponse429 | SubmitBulkReverseEmailLookupResponse500 | SubmitBulkReverseEmailLookupResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubmitBulkReverseEmailLookupBody,
) -> Response[
    SubmitBulkReverseEmailLookupResponse200
    | SubmitBulkReverseEmailLookupResponse400
    | SubmitBulkReverseEmailLookupResponse401
    | SubmitBulkReverseEmailLookupResponse402
    | SubmitBulkReverseEmailLookupResponse403
    | SubmitBulkReverseEmailLookupResponse404
    | SubmitBulkReverseEmailLookupResponse422
    | SubmitBulkReverseEmailLookupResponse429
    | SubmitBulkReverseEmailLookupResponse500
    | SubmitBulkReverseEmailLookupResponse503
]:
    """Find people by email (bulk)

     Submits up to 1,000 email addresses to look up in the background, so you never wait on, or time out,
    a single request. Poll the job with the returned jobId; once it is completed or failed, the poll
    returns the results, one per submitted email in the order you sent them.
    Use this instead of the single lookup when you have many emails.

    <span>⚡ <strong>Rate limit:</strong> 30 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> 2 credits per email lookup, charged at submit; non-hits refunded and
    misses billed when the job finishes&nbsp;<span title="Pricing shown is default pricing. Actual
    pricing may vary.">ⓘ</span></span>

    Args:
        body (SubmitBulkReverseEmailLookupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubmitBulkReverseEmailLookupResponse200 | SubmitBulkReverseEmailLookupResponse400 | SubmitBulkReverseEmailLookupResponse401 | SubmitBulkReverseEmailLookupResponse402 | SubmitBulkReverseEmailLookupResponse403 | SubmitBulkReverseEmailLookupResponse404 | SubmitBulkReverseEmailLookupResponse422 | SubmitBulkReverseEmailLookupResponse429 | SubmitBulkReverseEmailLookupResponse500 | SubmitBulkReverseEmailLookupResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SubmitBulkReverseEmailLookupBody,
) -> (
    SubmitBulkReverseEmailLookupResponse200
    | SubmitBulkReverseEmailLookupResponse400
    | SubmitBulkReverseEmailLookupResponse401
    | SubmitBulkReverseEmailLookupResponse402
    | SubmitBulkReverseEmailLookupResponse403
    | SubmitBulkReverseEmailLookupResponse404
    | SubmitBulkReverseEmailLookupResponse422
    | SubmitBulkReverseEmailLookupResponse429
    | SubmitBulkReverseEmailLookupResponse500
    | SubmitBulkReverseEmailLookupResponse503
    | None
):
    """Find people by email (bulk)

     Submits up to 1,000 email addresses to look up in the background, so you never wait on, or time out,
    a single request. Poll the job with the returned jobId; once it is completed or failed, the poll
    returns the results, one per submitted email in the order you sent them.
    Use this instead of the single lookup when you have many emails.

    <span>⚡ <strong>Rate limit:</strong> 30 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> 2 credits per email lookup, charged at submit; non-hits refunded and
    misses billed when the job finishes&nbsp;<span title="Pricing shown is default pricing. Actual
    pricing may vary.">ⓘ</span></span>

    Args:
        body (SubmitBulkReverseEmailLookupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubmitBulkReverseEmailLookupResponse200 | SubmitBulkReverseEmailLookupResponse400 | SubmitBulkReverseEmailLookupResponse401 | SubmitBulkReverseEmailLookupResponse402 | SubmitBulkReverseEmailLookupResponse403 | SubmitBulkReverseEmailLookupResponse404 | SubmitBulkReverseEmailLookupResponse422 | SubmitBulkReverseEmailLookupResponse429 | SubmitBulkReverseEmailLookupResponse500 | SubmitBulkReverseEmailLookupResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
