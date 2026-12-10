from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.add_to_do_not_contact_list_body_entries_item import AddToDoNotContactListBodyEntriesItem


T = TypeVar("T", bound="AddToDoNotContactListBody")


@_attrs_define
class AddToDoNotContactListBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        entries (list[AddToDoNotContactListBodyEntriesItem]): The people to add. Each entry identifies one person by
            email address, phone number, LinkedIn profile URL, or any combination of the three.
    """

    api_key: str
    entries: list[AddToDoNotContactListBodyEntriesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "apiKey": api_key,
                "entries": entries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_to_do_not_contact_list_body_entries_item import AddToDoNotContactListBodyEntriesItem  # noqa: PLC0415

        d = dict(src_dict)
        api_key = d.pop("apiKey")

        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = AddToDoNotContactListBodyEntriesItem.from_dict(entries_item_data)

            entries.append(entries_item)

        add_to_do_not_contact_list_body = cls(
            api_key=api_key,
            entries=entries,
        )

        add_to_do_not_contact_list_body.additional_properties = d
        return add_to_do_not_contact_list_body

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
