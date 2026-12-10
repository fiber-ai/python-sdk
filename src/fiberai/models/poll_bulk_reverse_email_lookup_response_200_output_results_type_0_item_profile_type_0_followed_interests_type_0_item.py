from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_followed_interests_type_0_item_items_type_0_item import (
        PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemItemsType0Item,
    )


T = TypeVar(
    "T", bound="PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0Item"
)


@_attrs_define
class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0Item:
    """
    Attributes:
        category (None | str | Unset):
        items (list[PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemIte
            msType0Item] | None | Unset):
    """

    category: None | str | Unset = UNSET
    items: (
        list[
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemItemsType0Item
        ]
        | None
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if category is not UNSET:
            field_dict["category"] = category
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_followed_interests_type_0_item_items_type_0_item import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemItemsType0Item,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))

        def _parse_items(
            data: object,
        ) -> (
            list[
                PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemItemsType0Item
            ]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemItemsType0Item.from_dict(
                        items_type_0_item_data
                    )

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
                    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemItemsType0Item
                ]
                | None
                | Unset,
                data,
            )

        items = _parse_items(d.pop("items", UNSET))

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_followed_interests_type_0_item = cls(
            category=category,
            items=items,
        )

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_followed_interests_type_0_item.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_followed_interests_type_0_item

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
