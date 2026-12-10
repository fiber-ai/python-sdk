from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.email_hashes_response_200_output_results_item_type_0_status import (
    EmailHashesResponse200OutputResultsItemType0Status,
)

if TYPE_CHECKING:
    from ..models.email_hashes_response_200_output_results_item_type_0_hashes import (
        EmailHashesResponse200OutputResultsItemType0Hashes,
    )


T = TypeVar("T", bound="EmailHashesResponse200OutputResultsItemType0")


@_attrs_define
class EmailHashesResponse200OutputResultsItemType0:
    """
    Attributes:
        status (EmailHashesResponse200OutputResultsItemType0Status):
        email (str): The address exactly as you supplied it, for correlating results with your input list.
        hashes (EmailHashesResponse200OutputResultsItemType0Hashes):
    """

    status: EmailHashesResponse200OutputResultsItemType0Status
    email: str
    hashes: EmailHashesResponse200OutputResultsItemType0Hashes
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        email = self.email

        hashes = self.hashes.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "email": email,
                "hashes": hashes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.email_hashes_response_200_output_results_item_type_0_hashes import (
            EmailHashesResponse200OutputResultsItemType0Hashes,  # noqa: PLC0415
        )

        d = dict(src_dict)
        status = EmailHashesResponse200OutputResultsItemType0Status(d.pop("status"))

        email = d.pop("email")

        hashes = EmailHashesResponse200OutputResultsItemType0Hashes.from_dict(d.pop("hashes"))

        email_hashes_response_200_output_results_item_type_0 = cls(
            status=status,
            email=email,
            hashes=hashes,
        )

        email_hashes_response_200_output_results_item_type_0.additional_properties = d
        return email_hashes_response_200_output_results_item_type_0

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
