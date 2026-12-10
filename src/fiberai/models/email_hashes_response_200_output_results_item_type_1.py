from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.email_hashes_response_200_output_results_item_type_1_status import (
    EmailHashesResponse200OutputResultsItemType1Status,
)

T = TypeVar("T", bound="EmailHashesResponse200OutputResultsItemType1")


@_attrs_define
class EmailHashesResponse200OutputResultsItemType1:
    """
    Attributes:
        status (EmailHashesResponse200OutputResultsItemType1Status):
        email (str): The input exactly as you supplied it, for correlating results with your input list.
        message (str): Why this input could not be hashed — blank, too long to be an address, or not a valid email
            address.
    """

    status: EmailHashesResponse200OutputResultsItemType1Status
    email: str
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        email = self.email

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "email": email,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = EmailHashesResponse200OutputResultsItemType1Status(d.pop("status"))

        email = d.pop("email")

        message = d.pop("message")

        email_hashes_response_200_output_results_item_type_1 = cls(
            status=status,
            email=email,
            message=message,
        )

        email_hashes_response_200_output_results_item_type_1.additional_properties = d
        return email_hashes_response_200_output_results_item_type_1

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
