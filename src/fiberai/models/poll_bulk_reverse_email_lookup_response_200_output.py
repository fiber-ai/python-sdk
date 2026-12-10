from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.poll_bulk_reverse_email_lookup_response_200_output_status import (
    PollBulkReverseEmailLookupResponse200OutputStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item import (
        PollBulkReverseEmailLookupResponse200OutputResultsType0Item,
    )


T = TypeVar("T", bound="PollBulkReverseEmailLookupResponse200Output")


@_attrs_define
class PollBulkReverseEmailLookupResponse200Output:
    """
    Attributes:
        job_id (str): ID of the job.
        status (PollBulkReverseEmailLookupResponse200OutputStatus): Where the job is. Results are returned once it is
            'completed' or 'failed'; a failed job returns the results it finished.
        submitted_count (int): Emails in the request, duplicates included. Each one was charged as a lookup at submit;
            every email that did not find a person is refunded when the job finishes.
        submitted_at (str): When the job was submitted (ISO 8601, UTC).
        unique_count (int | None | Unset): Distinct emails after ignoring case and the part after a '+'. Only these are
            looked up; duplicates share the result and are refunded. Null until processing starts.
        found_count (int | None | Unset): Distinct emails matched to a person so far. Null until processing starts.
        not_found_count (int | None | Unset): Distinct emails looked up with no person found so far. Null until
            processing starts.
        rejected_count (int | None | Unset): Distinct emails rejected before the lookup, such as disposable or role-
            based addresses or people who asked us not to share their details. Refunded. Null until processing starts.
        failed_count (int | None | Unset): Distinct emails we could not process because of an error on our side. They
            are not charged. Null until processing starts.
        started_at (None | str | Unset): When processing started (ISO 8601, UTC). Null while queued.
        completed_at (None | str | Unset): When the job finished or stopped (ISO 8601, UTC). Null while it is running.
        results (list[PollBulkReverseEmailLookupResponse200OutputResultsType0Item] | None | Unset): One result per
            submitted email, in the order submitted, a page at a time. Null until the job is 'completed' or 'failed'.
        next_page_token (None | str | Unset): Token to retrieve the next page of results. Pass as `nextPageToken` in the
            next poll. Null on the last page and while the job is running.
    """

    job_id: str
    status: PollBulkReverseEmailLookupResponse200OutputStatus
    submitted_count: int
    submitted_at: str
    unique_count: int | None | Unset = UNSET
    found_count: int | None | Unset = UNSET
    not_found_count: int | None | Unset = UNSET
    rejected_count: int | None | Unset = UNSET
    failed_count: int | None | Unset = UNSET
    started_at: None | str | Unset = UNSET
    completed_at: None | str | Unset = UNSET
    results: list[PollBulkReverseEmailLookupResponse200OutputResultsType0Item] | None | Unset = UNSET
    next_page_token: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = self.job_id

        status = self.status.value

        submitted_count = self.submitted_count

        submitted_at = self.submitted_at

        unique_count: int | None | Unset
        if isinstance(self.unique_count, Unset):
            unique_count = UNSET
        else:
            unique_count = self.unique_count

        found_count: int | None | Unset
        if isinstance(self.found_count, Unset):
            found_count = UNSET
        else:
            found_count = self.found_count

        not_found_count: int | None | Unset
        if isinstance(self.not_found_count, Unset):
            not_found_count = UNSET
        else:
            not_found_count = self.not_found_count

        rejected_count: int | None | Unset
        if isinstance(self.rejected_count, Unset):
            rejected_count = UNSET
        else:
            rejected_count = self.rejected_count

        failed_count: int | None | Unset
        if isinstance(self.failed_count, Unset):
            failed_count = UNSET
        else:
            failed_count = self.failed_count

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        else:
            started_at = self.started_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = self.completed_at

        results: list[dict[str, Any]] | None | Unset
        if isinstance(self.results, Unset):
            results = UNSET
        elif isinstance(self.results, list):
            results = []
            for results_type_0_item_data in self.results:
                results_type_0_item = results_type_0_item_data.to_dict()
                results.append(results_type_0_item)

        else:
            results = self.results

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobId": job_id,
                "status": status,
                "submittedCount": submitted_count,
                "submittedAt": submitted_at,
            }
        )
        if unique_count is not UNSET:
            field_dict["uniqueCount"] = unique_count
        if found_count is not UNSET:
            field_dict["foundCount"] = found_count
        if not_found_count is not UNSET:
            field_dict["notFoundCount"] = not_found_count
        if rejected_count is not UNSET:
            field_dict["rejectedCount"] = rejected_count
        if failed_count is not UNSET:
            field_dict["failedCount"] = failed_count
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if results is not UNSET:
            field_dict["results"] = results
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0Item,  # noqa: PLC0415
        )

        d = dict(src_dict)
        job_id = d.pop("jobId")

        status = PollBulkReverseEmailLookupResponse200OutputStatus(d.pop("status"))

        submitted_count = d.pop("submittedCount")

        submitted_at = d.pop("submittedAt")

        def _parse_unique_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unique_count = _parse_unique_count(d.pop("uniqueCount", UNSET))

        def _parse_found_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        found_count = _parse_found_count(d.pop("foundCount", UNSET))

        def _parse_not_found_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        not_found_count = _parse_not_found_count(d.pop("notFoundCount", UNSET))

        def _parse_rejected_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rejected_count = _parse_rejected_count(d.pop("rejectedCount", UNSET))

        def _parse_failed_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        failed_count = _parse_failed_count(d.pop("failedCount", UNSET))

        def _parse_started_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))

        def _parse_completed_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))

        def _parse_results(
            data: object,
        ) -> list[PollBulkReverseEmailLookupResponse200OutputResultsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                results_type_0 = []
                _results_type_0 = data
                for results_type_0_item_data in _results_type_0:
                    results_type_0_item = PollBulkReverseEmailLookupResponse200OutputResultsType0Item.from_dict(
                        results_type_0_item_data
                    )

                    results_type_0.append(results_type_0_item)

                return results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PollBulkReverseEmailLookupResponse200OutputResultsType0Item] | None | Unset, data)

        results = _parse_results(d.pop("results", UNSET))

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        poll_bulk_reverse_email_lookup_response_200_output = cls(
            job_id=job_id,
            status=status,
            submitted_count=submitted_count,
            submitted_at=submitted_at,
            unique_count=unique_count,
            found_count=found_count,
            not_found_count=not_found_count,
            rejected_count=rejected_count,
            failed_count=failed_count,
            started_at=started_at,
            completed_at=completed_at,
            results=results,
            next_page_token=next_page_token,
        )

        poll_bulk_reverse_email_lookup_response_200_output.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
