from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar(
    "T",
    bound="PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemItemsType0Item",
)


@_attrs_define
class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0FollowedInterestsType0ItemItemsType0Item:
    """
    Attributes:
        name (None | str | Unset):
        subtitle (None | str | Unset):
        url (None | str | Unset):
        caption (None | str | Unset):
        image_url (None | str | Unset):
    """

    name: None | str | Unset = UNSET
    subtitle: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    caption: None | str | Unset = UNSET
    image_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        subtitle: None | str | Unset
        if isinstance(self.subtitle, Unset):
            subtitle = UNSET
        else:
            subtitle = self.subtitle

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        caption: None | str | Unset
        if isinstance(self.caption, Unset):
            caption = UNSET
        else:
            caption = self.caption

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if url is not UNSET:
            field_dict["url"] = url
        if caption is not UNSET:
            field_dict["caption"] = caption
        if image_url is not UNSET:
            field_dict["image_url"] = image_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_subtitle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtitle = _parse_subtitle(d.pop("subtitle", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_caption(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caption = _parse_caption(d.pop("caption", UNSET))

        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("image_url", UNSET))

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_followed_interests_type_0_item_items_type_0_item = cls(
            name=name,
            subtitle=subtitle,
            url=url,
            caption=caption,
            image_url=image_url,
        )

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_followed_interests_type_0_item_items_type_0_item.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_followed_interests_type_0_item_items_type_0_item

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
