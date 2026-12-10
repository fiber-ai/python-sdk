from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_1_type import (
    ListDoNotContactEntriesResponse200OutputEntriesItemType1Type,
)

T = TypeVar("T", bound="ListDoNotContactEntriesResponse200OutputEntriesItemType1")


@_attrs_define
class ListDoNotContactEntriesResponse200OutputEntriesItemType1:
    """
    Attributes:
        added_at (str): When this entry was added, in ISO 8601 format, like '2026-01-15T09:30:00.000Z'.
        type_ (ListDoNotContactEntriesResponse200OutputEntriesItemType1Type): `phoneNumber` is the one field set on this
            item.
        phone_number (str): The phone number on the list in international format, like '+14155550123'.
    """

    added_at: str
    type_: ListDoNotContactEntriesResponse200OutputEntriesItemType1Type
    phone_number: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        added_at = self.added_at

        type_ = self.type_.value

        phone_number = self.phone_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "addedAt": added_at,
                "type": type_,
                "phoneNumber": phone_number,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        added_at = d.pop("addedAt")

        type_ = ListDoNotContactEntriesResponse200OutputEntriesItemType1Type(d.pop("type"))

        phone_number = d.pop("phoneNumber")

        list_do_not_contact_entries_response_200_output_entries_item_type_1 = cls(
            added_at=added_at,
            type_=type_,
            phone_number=phone_number,
        )

        list_do_not_contact_entries_response_200_output_entries_item_type_1.additional_properties = d
        return list_do_not_contact_entries_response_200_output_entries_item_type_1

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
