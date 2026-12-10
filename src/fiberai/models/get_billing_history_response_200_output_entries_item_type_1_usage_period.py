from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_billing_history_response_200_output_entries_item_type_1_usage_period_type import (
    GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriodType,
)

T = TypeVar("T", bound="GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriod")


@_attrs_define
class GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriod:
    """The billing period this top-up's credits were added to.

    Attributes:
        id (str): ID of the billing period.
        starts_at (str): When the billing period starts (ISO 8601, UTC).
        ends_at (str): When the billing period ends (ISO 8601, UTC).
        type_ (GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriodType): This purchase added credits to an
            existing billing period.
    """

    id: str
    starts_at: str
    ends_at: str
    type_: GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriodType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        starts_at = self.starts_at

        ends_at = self.ends_at

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "startsAt": starts_at,
                "endsAt": ends_at,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        starts_at = d.pop("startsAt")

        ends_at = d.pop("endsAt")

        type_ = GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriodType(d.pop("type"))

        get_billing_history_response_200_output_entries_item_type_1_usage_period = cls(
            id=id,
            starts_at=starts_at,
            ends_at=ends_at,
            type_=type_,
        )

        get_billing_history_response_200_output_entries_item_type_1_usage_period.additional_properties = d
        return get_billing_history_response_200_output_entries_item_type_1_usage_period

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
