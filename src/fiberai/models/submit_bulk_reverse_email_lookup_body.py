from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SubmitBulkReverseEmailLookupBody")


@_attrs_define
class SubmitBulkReverseEmailLookupBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        emails (list[str]): The email addresses to look up. Duplicates are looked up once and charged once; each
            submitted email still gets its own result, in the order submitted. An address we cannot resolve is returned as a
            rejected result instead of failing the whole request.
    """

    api_key: str
    emails: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        emails = self.emails

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "apiKey": api_key,
                "emails": emails,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_key = d.pop("apiKey")

        emails = cast(list[str], d.pop("emails"))

        submit_bulk_reverse_email_lookup_body = cls(
            api_key=api_key,
            emails=emails,
        )

        submit_bulk_reverse_email_lookup_body.additional_properties = d
        return submit_bulk_reverse_email_lookup_body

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
