from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.submit_bulk_reverse_email_lookup_response_200_output_status import (
    SubmitBulkReverseEmailLookupResponse200OutputStatus,
)

T = TypeVar("T", bound="SubmitBulkReverseEmailLookupResponse200Output")


@_attrs_define
class SubmitBulkReverseEmailLookupResponse200Output:
    """
    Attributes:
        job_id (str): ID of the job. Poll it to get its status and, once finished, its results.
        status (SubmitBulkReverseEmailLookupResponse200OutputStatus): A new job always starts queued.
        submitted_count (int): Emails in the request, duplicates included. Each one is charged as a lookup now; every
            email that does not find a person is refunded when the job finishes.
    """

    job_id: str
    status: SubmitBulkReverseEmailLookupResponse200OutputStatus
    submitted_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = self.job_id

        status = self.status.value

        submitted_count = self.submitted_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobId": job_id,
                "status": status,
                "submittedCount": submitted_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        job_id = d.pop("jobId")

        status = SubmitBulkReverseEmailLookupResponse200OutputStatus(d.pop("status"))

        submitted_count = d.pop("submittedCount")

        submit_bulk_reverse_email_lookup_response_200_output = cls(
            job_id=job_id,
            status=status,
            submitted_count=submitted_count,
        )

        submit_bulk_reverse_email_lookup_response_200_output.additional_properties = d
        return submit_bulk_reverse_email_lookup_response_200_output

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
