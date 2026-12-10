from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_status import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0 import (
        PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0,
    )
    from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_rejection_type_0 import (
        PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0,
    )


T = TypeVar("T", bound="PollBulkReverseEmailLookupResponse200OutputResultsType0Item")


@_attrs_define
class PollBulkReverseEmailLookupResponse200OutputResultsType0Item:
    """
    Attributes:
        email (str): The email exactly as submitted.
        status (PollBulkReverseEmailLookupResponse200OutputResultsType0ItemStatus): The outcome for this email. 'failed'
            means an error on our side (not charged), or that the job stopped before reaching it.
        profile (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0 | Unset): The person's
            LinkedIn profile when status is 'found'; null otherwise.
        rejection (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0 | Unset): Why the
            email was rejected. Set only when status is 'rejected'.
    """

    email: str
    status: PollBulkReverseEmailLookupResponse200OutputResultsType0ItemStatus
    profile: None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0 | Unset = UNSET
    rejection: None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0 import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0,  # noqa: PLC0415
        )
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_rejection_type_0 import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0,  # noqa: PLC0415
        )

        email = self.email

        status = self.status.value

        profile: dict[str, Any] | None | Unset
        if isinstance(self.profile, Unset):
            profile = UNSET
        elif isinstance(self.profile, PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0):
            profile = self.profile.to_dict()
        else:
            profile = self.profile

        rejection: dict[str, Any] | None | Unset
        if isinstance(self.rejection, Unset):
            rejection = UNSET
        elif isinstance(self.rejection, PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0):
            rejection = self.rejection.to_dict()
        else:
            rejection = self.rejection

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "status": status,
            }
        )
        if profile is not UNSET:
            field_dict["profile"] = profile
        if rejection is not UNSET:
            field_dict["rejection"] = rejection

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0 import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0,  # noqa: PLC0415
        )
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_rejection_type_0 import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        email = d.pop("email")

        status = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemStatus(d.pop("status"))

        def _parse_profile(
            data: object,
        ) -> None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                profile_type_0 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0.from_dict(data)

                return profile_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0 | Unset, data)

        profile = _parse_profile(d.pop("profile", UNSET))

        def _parse_rejection(
            data: object,
        ) -> None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rejection_type_0 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0.from_dict(
                    data
                )

                return rejection_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemRejectionType0 | Unset, data)

        rejection = _parse_rejection(d.pop("rejection", UNSET))

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item = cls(
            email=email,
            status=status,
            profile=profile,
            rejection=rejection,
        )

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item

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
