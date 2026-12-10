from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.remove_from_do_not_contact_list_response_200_output_data_item_type_1_status import (
    RemoveFromDoNotContactListResponse200OutputDataItemType1Status,
)

T = TypeVar("T", bound="RemoveFromDoNotContactListResponse200OutputDataItemType1")


@_attrs_define
class RemoveFromDoNotContactListResponse200OutputDataItemType1:
    """Your do-not-contact list has no entry for this value.

    Attributes:
        status (RemoveFromDoNotContactListResponse200OutputDataItemType1Status):
    """

    status: RemoveFromDoNotContactListResponse200OutputDataItemType1Status
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = RemoveFromDoNotContactListResponse200OutputDataItemType1Status(d.pop("status"))

        remove_from_do_not_contact_list_response_200_output_data_item_type_1 = cls(
            status=status,
        )

        remove_from_do_not_contact_list_response_200_output_data_item_type_1.additional_properties = d
        return remove_from_do_not_contact_list_response_200_output_data_item_type_1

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
