from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_0 import (
        ListDoNotContactEntriesResponse200OutputEntriesItemType0,
    )
    from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_1 import (
        ListDoNotContactEntriesResponse200OutputEntriesItemType1,
    )
    from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_2 import (
        ListDoNotContactEntriesResponse200OutputEntriesItemType2,
    )


T = TypeVar("T", bound="ListDoNotContactEntriesResponse200Output")


@_attrs_define
class ListDoNotContactEntriesResponse200Output:
    """
    Attributes:
        entries (list[ListDoNotContactEntriesResponse200OutputEntriesItemType0 |
            ListDoNotContactEntriesResponse200OutputEntriesItemType1 |
            ListDoNotContactEntriesResponse200OutputEntriesItemType2]): The entries on this page, oldest first.
        next_page_token (None | str | Unset): Send this to get the next page. Null when this is the last page.
    """

    entries: list[
        ListDoNotContactEntriesResponse200OutputEntriesItemType0
        | ListDoNotContactEntriesResponse200OutputEntriesItemType1
        | ListDoNotContactEntriesResponse200OutputEntriesItemType2
    ]
    next_page_token: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_0 import (
            ListDoNotContactEntriesResponse200OutputEntriesItemType0,  # noqa: PLC0415
        )
        from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_1 import (
            ListDoNotContactEntriesResponse200OutputEntriesItemType1,  # noqa: PLC0415
        )

        entries = []
        for entries_item_data in self.entries:
            entries_item: dict[str, Any]
            if isinstance(entries_item_data, ListDoNotContactEntriesResponse200OutputEntriesItemType0):
                entries_item = entries_item_data.to_dict()
            elif isinstance(entries_item_data, ListDoNotContactEntriesResponse200OutputEntriesItemType1):
                entries_item = entries_item_data.to_dict()
            else:
                entries_item = entries_item_data.to_dict()

            entries.append(entries_item)

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entries": entries,
            }
        )
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_0 import (
            ListDoNotContactEntriesResponse200OutputEntriesItemType0,  # noqa: PLC0415
        )
        from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_1 import (
            ListDoNotContactEntriesResponse200OutputEntriesItemType1,  # noqa: PLC0415
        )
        from ..models.list_do_not_contact_entries_response_200_output_entries_item_type_2 import (
            ListDoNotContactEntriesResponse200OutputEntriesItemType2,  # noqa: PLC0415
        )

        d = dict(src_dict)
        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:

            def _parse_entries_item(
                data: object,
            ) -> (
                ListDoNotContactEntriesResponse200OutputEntriesItemType0
                | ListDoNotContactEntriesResponse200OutputEntriesItemType1
                | ListDoNotContactEntriesResponse200OutputEntriesItemType2
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    entries_item_type_0 = ListDoNotContactEntriesResponse200OutputEntriesItemType0.from_dict(data)

                    return entries_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    entries_item_type_1 = ListDoNotContactEntriesResponse200OutputEntriesItemType1.from_dict(data)

                    return entries_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                entries_item_type_2 = ListDoNotContactEntriesResponse200OutputEntriesItemType2.from_dict(data)

                return entries_item_type_2

            entries_item = _parse_entries_item(entries_item_data)

            entries.append(entries_item)

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        list_do_not_contact_entries_response_200_output = cls(
            entries=entries,
            next_page_token=next_page_token,
        )

        list_do_not_contact_entries_response_200_output.additional_properties = d
        return list_do_not_contact_entries_response_200_output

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
