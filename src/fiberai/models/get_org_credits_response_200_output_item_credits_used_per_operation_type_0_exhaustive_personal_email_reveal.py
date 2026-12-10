from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetOrgCreditsResponse200OutputItemCreditsUsedPerOperationType0ExhaustivePersonalEmailReveal")


@_attrs_define
class GetOrgCreditsResponse200OutputItemCreditsUsedPerOperationType0ExhaustivePersonalEmailReveal:
    """
    Attributes:
        quantity (float): Units of this operation used in the billing period, net of refunds.
        credits_used (float): Credits spent on this operation in the billing period, net of refunds.
    """

    quantity: float
    credits_used: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quantity = self.quantity

        credits_used = self.credits_used

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quantity": quantity,
                "creditsUsed": credits_used,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quantity = d.pop("quantity")

        credits_used = d.pop("creditsUsed")

        get_org_credits_response_200_output_item_credits_used_per_operation_type_0_exhaustive_personal_email_reveal = (
            cls(
                quantity=quantity,
                credits_used=credits_used,
            )
        )

        get_org_credits_response_200_output_item_credits_used_per_operation_type_0_exhaustive_personal_email_reveal.additional_properties = d
        return (
            get_org_credits_response_200_output_item_credits_used_per_operation_type_0_exhaustive_personal_email_reveal
        )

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
