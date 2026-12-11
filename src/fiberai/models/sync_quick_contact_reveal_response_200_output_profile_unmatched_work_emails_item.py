from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sync_quick_contact_reveal_response_200_output_profile_unmatched_work_emails_item_status_type_1 import (
    SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType1,
)
from ..models.sync_quick_contact_reveal_response_200_output_profile_unmatched_work_emails_item_status_type_2_type_1 import (
    SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType2Type1,
)
from ..models.sync_quick_contact_reveal_response_200_output_profile_unmatched_work_emails_item_status_type_3_type_1 import (
    SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType3Type1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItem")


@_attrs_define
class SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItem:
    """
    Attributes:
        email (str):
        type_ (str):
        status (None | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType1 |
            SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType2Type1 |
            SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType3Type1 | Unset): Email
            verification result. Only emails with `valid` have passed deliverability verification; `unknown` emails were
            returned without an affirmative verification and should be treated cautiously for outbound sending.
        deliverability_score (float | None | Unset): Confidence score ranking deliverability for this email. Higher
            values indicate higher likelihood of delivery.
        is_catch_all (bool | None | Unset): Whether the domain accepts email to any address (catch-all). Catch-all
            domains make individual address verification unreliable — the address may appear valid but not actually be
            monitored.
    """

    email: str
    type_: str
    status: (
        None
        | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType1
        | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType2Type1
        | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType3Type1
        | Unset
    ) = UNSET
    deliverability_score: float | None | Unset = UNSET
    is_catch_all: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        type_ = self.type_

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType1):
            status = self.status.value
        elif isinstance(
            self.status, SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType2Type1
        ):
            status = self.status.value
        elif isinstance(
            self.status, SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType3Type1
        ):
            status = self.status.value
        else:
            status = self.status

        deliverability_score: float | None | Unset
        if isinstance(self.deliverability_score, Unset):
            deliverability_score = UNSET
        else:
            deliverability_score = self.deliverability_score

        is_catch_all: bool | None | Unset
        if isinstance(self.is_catch_all, Unset):
            is_catch_all = UNSET
        else:
            is_catch_all = self.is_catch_all

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "type": type_,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if deliverability_score is not UNSET:
            field_dict["deliverabilityScore"] = deliverability_score
        if is_catch_all is not UNSET:
            field_dict["isCatchAll"] = is_catch_all

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        type_ = d.pop("type")

        def _parse_status(
            data: object,
        ) -> (
            None
            | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType1
            | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType2Type1
            | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType1(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_2_type_1 = (
                    SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType2Type1(data)
                )

                return status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_3_type_1 = (
                    SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType3Type1(data)
                )

                return status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType1
                | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType2Type1
                | SyncQuickContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatusType3Type1
                | Unset,
                data,
            )

        status = _parse_status(d.pop("status", UNSET))

        def _parse_deliverability_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        deliverability_score = _parse_deliverability_score(d.pop("deliverabilityScore", UNSET))

        def _parse_is_catch_all(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_catch_all = _parse_is_catch_all(d.pop("isCatchAll", UNSET))

        sync_quick_contact_reveal_response_200_output_profile_unmatched_work_emails_item = cls(
            email=email,
            type_=type_,
            status=status,
            deliverability_score=deliverability_score,
            is_catch_all=is_catch_all,
        )

        sync_quick_contact_reveal_response_200_output_profile_unmatched_work_emails_item.additional_properties = d
        return sync_quick_contact_reveal_response_200_output_profile_unmatched_work_emails_item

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
