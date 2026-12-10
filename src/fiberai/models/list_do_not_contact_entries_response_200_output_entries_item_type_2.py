from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_2_type import (
    ListDoNotContactEntriesResponse200OutputEntriesItemType2Type,
)

T = TypeVar("T", bound="ListDoNotContactEntriesResponse200OutputEntriesItemType2")


@_attrs_define
class ListDoNotContactEntriesResponse200OutputEntriesItemType2:
    """
    Attributes:
        added_at (str): When this entry was added, in ISO 8601 format, like '2026-01-15T09:30:00.000Z'.
        type_ (ListDoNotContactEntriesResponse200OutputEntriesItemType2Type): `linkedinUrl` is the one field set on this
            item.
        linkedin_url (str): The LinkedIn profile URL on the list. A profile added under an older URL is also listed
            under its current one.
    """

    added_at: str
    type_: ListDoNotContactEntriesResponse200OutputEntriesItemType2Type
    linkedin_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        added_at = self.added_at

        type_ = self.type_.value

        linkedin_url = self.linkedin_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "addedAt": added_at,
                "type": type_,
                "linkedinUrl": linkedin_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        added_at = d.pop("addedAt")

        type_ = ListDoNotContactEntriesResponse200OutputEntriesItemType2Type(d.pop("type"))

        linkedin_url = d.pop("linkedinUrl")

        list_do_not_contact_entries_response_200_output_entries_item_type_2 = cls(
            added_at=added_at,
            type_=type_,
            linkedin_url=linkedin_url,
        )

        list_do_not_contact_entries_response_200_output_entries_item_type_2.additional_properties = d
        return list_do_not_contact_entries_response_200_output_entries_item_type_2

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
