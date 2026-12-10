from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0")


@_attrs_define
class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0:
    """Why the email was rejected. Set only when status is 'rejected'.

    Attributes:
        reason (str): Machine-readable reason, for example 'disposable_or_anonymous_email', 'role_based_mailbox',
            'invalid_email' or 'opted_out'. New reasons may be added.
        message (str): Human-readable explanation.
    """

    reason: str
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        message = d.pop("message")

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_rejection_type_0 = cls(
            reason=reason,
            message=message,
        )

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_rejection_type_0.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_rejection_type_0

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
