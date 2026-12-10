from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.remove_from_do_not_contact_list_response_200_output_data_item_type_2_reason import (
    RemoveFromDoNotContactListResponse200OutputDataItemType2Reason,
)
from ..models.remove_from_do_not_contact_list_response_200_output_data_item_type_2_status import (
    RemoveFromDoNotContactListResponse200OutputDataItemType2Status,
)

T = TypeVar("T", bound="RemoveFromDoNotContactListResponse200OutputDataItemType2")


@_attrs_define
class RemoveFromDoNotContactListResponse200OutputDataItemType2:
    """The entry could not be used. Nothing was changed for it.

    Attributes:
        status (RemoveFromDoNotContactListResponse200OutputDataItemType2Status):
        reason (RemoveFromDoNotContactListResponse200OutputDataItemType2Reason): What was wrong with this entry.
        message (str): How to correct this entry.
    """

    status: RemoveFromDoNotContactListResponse200OutputDataItemType2Status
    reason: RemoveFromDoNotContactListResponse200OutputDataItemType2Reason
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        reason = self.reason.value

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "reason": reason,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = RemoveFromDoNotContactListResponse200OutputDataItemType2Status(d.pop("status"))

        reason = RemoveFromDoNotContactListResponse200OutputDataItemType2Reason(d.pop("reason"))

        message = d.pop("message")

        remove_from_do_not_contact_list_response_200_output_data_item_type_2 = cls(
            status=status,
            reason=reason,
            message=message,
        )

        remove_from_do_not_contact_list_response_200_output_data_item_type_2.additional_properties = d
        return remove_from_do_not_contact_list_response_200_output_data_item_type_2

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
