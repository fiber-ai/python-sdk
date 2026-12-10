from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.poll_bulk_reverse_email_lookup_response_200 import PollBulkReverseEmailLookupResponse200
from ...models.poll_bulk_reverse_email_lookup_response_400 import PollBulkReverseEmailLookupResponse400
from ...models.poll_bulk_reverse_email_lookup_response_401 import PollBulkReverseEmailLookupResponse401
from ...models.poll_bulk_reverse_email_lookup_response_402 import PollBulkReverseEmailLookupResponse402
from ...models.poll_bulk_reverse_email_lookup_response_403 import PollBulkReverseEmailLookupResponse403
from ...models.poll_bulk_reverse_email_lookup_response_404 import PollBulkReverseEmailLookupResponse404
from ...models.poll_bulk_reverse_email_lookup_response_422 import PollBulkReverseEmailLookupResponse422
from ...models.poll_bulk_reverse_email_lookup_response_429 import PollBulkReverseEmailLookupResponse429
from ...models.poll_bulk_reverse_email_lookup_response_500 import PollBulkReverseEmailLookupResponse500
from ...models.poll_bulk_reverse_email_lookup_response_503 import PollBulkReverseEmailLookupResponse503
from ...types import UNSET, Response, Unset


def _get_kwargs(
    job_id: str,
    *,
    api_key: str,
    next_page_token: None | str | Unset = UNSET,
    page_size: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["apiKey"] = api_key

    json_next_page_token: None | str | Unset
    if isinstance(next_page_token, Unset):
        json_next_page_token = UNSET
    else:
        json_next_page_token = next_page_token
    params["nextPageToken"] = json_next_page_token

    json_page_size: int | None | Unset
    if isinstance(page_size, Unset):
        json_page_size = UNSET
    else:
        json_page_size = page_size
    params["pageSize"] = json_page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/email-to-person/bulk/jobs/{job_id}".format(
            job_id=quote(str(job_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    PollBulkReverseEmailLookupResponse200
    | PollBulkReverseEmailLookupResponse400
    | PollBulkReverseEmailLookupResponse401
    | PollBulkReverseEmailLookupResponse402
    | PollBulkReverseEmailLookupResponse403
    | PollBulkReverseEmailLookupResponse404
    | PollBulkReverseEmailLookupResponse422
    | PollBulkReverseEmailLookupResponse429
    | PollBulkReverseEmailLookupResponse500
    | PollBulkReverseEmailLookupResponse503
    | None
):
    if response.status_code == 200:
        response_200 = PollBulkReverseEmailLookupResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PollBulkReverseEmailLookupResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PollBulkReverseEmailLookupResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = PollBulkReverseEmailLookupResponse402.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = PollBulkReverseEmailLookupResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PollBulkReverseEmailLookupResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PollBulkReverseEmailLookupResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PollBulkReverseEmailLookupResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PollBulkReverseEmailLookupResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = PollBulkReverseEmailLookupResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    PollBulkReverseEmailLookupResponse200
    | PollBulkReverseEmailLookupResponse400
    | PollBulkReverseEmailLookupResponse401
    | PollBulkReverseEmailLookupResponse402
    | PollBulkReverseEmailLookupResponse403
    | PollBulkReverseEmailLookupResponse404
    | PollBulkReverseEmailLookupResponse422
    | PollBulkReverseEmailLookupResponse429
    | PollBulkReverseEmailLookupResponse500
    | PollBulkReverseEmailLookupResponse503
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
    next_page_token: None | str | Unset = UNSET,
    page_size: int | None | Unset = UNSET,
) -> Response[
    PollBulkReverseEmailLookupResponse200
    | PollBulkReverseEmailLookupResponse400
    | PollBulkReverseEmailLookupResponse401
    | PollBulkReverseEmailLookupResponse402
    | PollBulkReverseEmailLookupResponse403
    | PollBulkReverseEmailLookupResponse404
    | PollBulkReverseEmailLookupResponse422
    | PollBulkReverseEmailLookupResponse429
    | PollBulkReverseEmailLookupResponse500
    | PollBulkReverseEmailLookupResponse503
]:
    """Poll bulk email lookup

     Returns a bulk email lookup job's status and counts. Poll until the job finishes; from then on the
    response also contains the results, one per submitted email in the order you sent them, a page at a
    time. Pass `nextPageToken` back to get the next page.

    <span>⚡ <strong>Rate limit:</strong> 300 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        job_id (str):
        api_key (str):
        next_page_token (None | str | Unset):
        page_size (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PollBulkReverseEmailLookupResponse200 | PollBulkReverseEmailLookupResponse400 | PollBulkReverseEmailLookupResponse401 | PollBulkReverseEmailLookupResponse402 | PollBulkReverseEmailLookupResponse403 | PollBulkReverseEmailLookupResponse404 | PollBulkReverseEmailLookupResponse422 | PollBulkReverseEmailLookupResponse429 | PollBulkReverseEmailLookupResponse500 | PollBulkReverseEmailLookupResponse503]
    """

    kwargs = _get_kwargs(
        job_id=job_id,
        api_key=api_key,
        next_page_token=next_page_token,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
    next_page_token: None | str | Unset = UNSET,
    page_size: int | None | Unset = UNSET,
) -> (
    PollBulkReverseEmailLookupResponse200
    | PollBulkReverseEmailLookupResponse400
    | PollBulkReverseEmailLookupResponse401
    | PollBulkReverseEmailLookupResponse402
    | PollBulkReverseEmailLookupResponse403
    | PollBulkReverseEmailLookupResponse404
    | PollBulkReverseEmailLookupResponse422
    | PollBulkReverseEmailLookupResponse429
    | PollBulkReverseEmailLookupResponse500
    | PollBulkReverseEmailLookupResponse503
    | None
):
    """Poll bulk email lookup

     Returns a bulk email lookup job's status and counts. Poll until the job finishes; from then on the
    response also contains the results, one per submitted email in the order you sent them, a page at a
    time. Pass `nextPageToken` back to get the next page.

    <span>⚡ <strong>Rate limit:</strong> 300 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        job_id (str):
        api_key (str):
        next_page_token (None | str | Unset):
        page_size (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PollBulkReverseEmailLookupResponse200 | PollBulkReverseEmailLookupResponse400 | PollBulkReverseEmailLookupResponse401 | PollBulkReverseEmailLookupResponse402 | PollBulkReverseEmailLookupResponse403 | PollBulkReverseEmailLookupResponse404 | PollBulkReverseEmailLookupResponse422 | PollBulkReverseEmailLookupResponse429 | PollBulkReverseEmailLookupResponse500 | PollBulkReverseEmailLookupResponse503
    """

    return sync_detailed(
        job_id=job_id,
        client=client,
        api_key=api_key,
        next_page_token=next_page_token,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
    next_page_token: None | str | Unset = UNSET,
    page_size: int | None | Unset = UNSET,
) -> Response[
    PollBulkReverseEmailLookupResponse200
    | PollBulkReverseEmailLookupResponse400
    | PollBulkReverseEmailLookupResponse401
    | PollBulkReverseEmailLookupResponse402
    | PollBulkReverseEmailLookupResponse403
    | PollBulkReverseEmailLookupResponse404
    | PollBulkReverseEmailLookupResponse422
    | PollBulkReverseEmailLookupResponse429
    | PollBulkReverseEmailLookupResponse500
    | PollBulkReverseEmailLookupResponse503
]:
    """Poll bulk email lookup

     Returns a bulk email lookup job's status and counts. Poll until the job finishes; from then on the
    response also contains the results, one per submitted email in the order you sent them, a page at a
    time. Pass `nextPageToken` back to get the next page.

    <span>⚡ <strong>Rate limit:</strong> 300 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        job_id (str):
        api_key (str):
        next_page_token (None | str | Unset):
        page_size (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PollBulkReverseEmailLookupResponse200 | PollBulkReverseEmailLookupResponse400 | PollBulkReverseEmailLookupResponse401 | PollBulkReverseEmailLookupResponse402 | PollBulkReverseEmailLookupResponse403 | PollBulkReverseEmailLookupResponse404 | PollBulkReverseEmailLookupResponse422 | PollBulkReverseEmailLookupResponse429 | PollBulkReverseEmailLookupResponse500 | PollBulkReverseEmailLookupResponse503]
    """

    kwargs = _get_kwargs(
        job_id=job_id,
        api_key=api_key,
        next_page_token=next_page_token,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    job_id: str,
    *,
    client: AuthenticatedClient | Client,
    api_key: str,
    next_page_token: None | str | Unset = UNSET,
    page_size: int | None | Unset = UNSET,
) -> (
    PollBulkReverseEmailLookupResponse200
    | PollBulkReverseEmailLookupResponse400
    | PollBulkReverseEmailLookupResponse401
    | PollBulkReverseEmailLookupResponse402
    | PollBulkReverseEmailLookupResponse403
    | PollBulkReverseEmailLookupResponse404
    | PollBulkReverseEmailLookupResponse422
    | PollBulkReverseEmailLookupResponse429
    | PollBulkReverseEmailLookupResponse500
    | PollBulkReverseEmailLookupResponse503
    | None
):
    """Poll bulk email lookup

     Returns a bulk email lookup job's status and counts. Poll until the job finishes; from then on the
    response also contains the results, one per submitted email in the order you sent them, a page at a
    time. Pass `nextPageToken` back to get the next page.

    <span>⚡ <strong>Rate limit:</strong> 300 requests per 1 minute</span>

    <span>💰 <strong>Cost:</strong> FREE! No credits are charged for this API.&nbsp;<span title="Pricing
    shown is default pricing. Actual pricing may vary.">ⓘ</span></span>

    Args:
        job_id (str):
        api_key (str):
        next_page_token (None | str | Unset):
        page_size (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PollBulkReverseEmailLookupResponse200 | PollBulkReverseEmailLookupResponse400 | PollBulkReverseEmailLookupResponse401 | PollBulkReverseEmailLookupResponse402 | PollBulkReverseEmailLookupResponse403 | PollBulkReverseEmailLookupResponse404 | PollBulkReverseEmailLookupResponse422 | PollBulkReverseEmailLookupResponse429 | PollBulkReverseEmailLookupResponse500 | PollBulkReverseEmailLookupResponse503
    """

    return (
        await asyncio_detailed(
            job_id=job_id,
            client=client,
            api_key=api_key,
            next_page_token=next_page_token,
            page_size=page_size,
        )
    ).parsed
