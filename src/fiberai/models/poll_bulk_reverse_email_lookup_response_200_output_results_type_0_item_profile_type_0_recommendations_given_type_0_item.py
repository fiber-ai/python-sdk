from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0RecommendationsGivenType0Item"
)


@_attrs_define
class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0RecommendationsGivenType0Item:
    """
    Attributes:
        recipient_name (None | str | Unset):
        recipient_linkedin_slug (None | str | Unset):
        subtitle (None | str | Unset):
        body (None | str | Unset):
    """

    recipient_name: None | str | Unset = UNSET
    recipient_linkedin_slug: None | str | Unset = UNSET
    subtitle: None | str | Unset = UNSET
    body: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recipient_name: None | str | Unset
        if isinstance(self.recipient_name, Unset):
            recipient_name = UNSET
        else:
            recipient_name = self.recipient_name

        recipient_linkedin_slug: None | str | Unset
        if isinstance(self.recipient_linkedin_slug, Unset):
            recipient_linkedin_slug = UNSET
        else:
            recipient_linkedin_slug = self.recipient_linkedin_slug

        subtitle: None | str | Unset
        if isinstance(self.subtitle, Unset):
            subtitle = UNSET
        else:
            subtitle = self.subtitle

        body: None | str | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        else:
            body = self.body

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if recipient_name is not UNSET:
            field_dict["recipient_name"] = recipient_name
        if recipient_linkedin_slug is not UNSET:
            field_dict["recipient_linkedin_slug"] = recipient_linkedin_slug
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if body is not UNSET:
            field_dict["body"] = body

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_recipient_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recipient_name = _parse_recipient_name(d.pop("recipient_name", UNSET))

        def _parse_recipient_linkedin_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recipient_linkedin_slug = _parse_recipient_linkedin_slug(d.pop("recipient_linkedin_slug", UNSET))

        def _parse_subtitle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtitle = _parse_subtitle(d.pop("subtitle", UNSET))

        def _parse_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body = _parse_body(d.pop("body", UNSET))

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_recommendations_given_type_0_item = cls(
            recipient_name=recipient_name,
            recipient_linkedin_slug=recipient_linkedin_slug,
            subtitle=subtitle,
            body=body,
        )

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_recommendations_given_type_0_item.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_recommendations_given_type_0_item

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
