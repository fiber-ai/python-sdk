from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sync_budgeted_contact_reveal_response_200_output_profile_unmatched_work_emails_item_status import (
    SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatus,
)
from ..models.sync_budgeted_contact_reveal_response_200_output_profile_unmatched_work_emails_item_type import (
    SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItem")


@_attrs_define
class SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItem:
    """
    Attributes:
        email (str):
        type_ (SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemType): Whether this address is a
            work email or a personal email.
        status (SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatus): Deliverability of this
            address. Only `valid` has passed a deliverability check.
        deliverability_score (float | None | Unset): Confidence score ranking deliverability for this email. Higher
            values indicate higher likelihood of delivery.
        is_catch_all (bool | None | Unset): Whether the domain accepts email to any address (catch-all). Catch-all
            domains make individual address verification unreliable — the address may appear valid but not actually be
            monitored.
    """

    email: str
    type_: SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemType
    status: SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatus
    deliverability_score: float | None | Unset = UNSET
    is_catch_all: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        type_ = self.type_.value

        status = self.status.value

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
                "status": status,
            }
        )
        if deliverability_score is not UNSET:
            field_dict["deliverabilityScore"] = deliverability_score
        if is_catch_all is not UNSET:
            field_dict["isCatchAll"] = is_catch_all

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        type_ = SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemType(d.pop("type"))

        status = SyncBudgetedContactRevealResponse200OutputProfileUnmatchedWorkEmailsItemStatus(d.pop("status"))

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

        sync_budgeted_contact_reveal_response_200_output_profile_unmatched_work_emails_item = cls(
            email=email,
            type_=type_,
            status=status,
            deliverability_score=deliverability_score,
            is_catch_all=is_catch_all,
        )

        sync_budgeted_contact_reveal_response_200_output_profile_unmatched_work_emails_item.additional_properties = d
        return sync_budgeted_contact_reveal_response_200_output_profile_unmatched_work_emails_item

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
