from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_organization_setting_definitions_response_200_output_definitions_item_key import (
    ListOrganizationSettingDefinitionsResponse200OutputDefinitionsItemKey,
)

T = TypeVar("T", bound="ListOrganizationSettingDefinitionsResponse200OutputDefinitionsItem")


@_attrs_define
class ListOrganizationSettingDefinitionsResponse200OutputDefinitionsItem:
    """
    Attributes:
        key (ListOrganizationSettingDefinitionsResponse200OutputDefinitionsItemKey):
        name (str): Short display name, such as "List Refreshed" Slack Alerts.
        description (str): What the setting controls.
        default_value (bool): The value your organization has for this setting until it changes it.
    """

    key: ListOrganizationSettingDefinitionsResponse200OutputDefinitionsItemKey
    name: str
    description: str
    default_value: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key.value

        name = self.name

        description = self.description

        default_value = self.default_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
                "description": description,
                "defaultValue": default_value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = ListOrganizationSettingDefinitionsResponse200OutputDefinitionsItemKey(d.pop("key"))

        name = d.pop("name")

        description = d.pop("description")

        default_value = d.pop("defaultValue")

        list_organization_setting_definitions_response_200_output_definitions_item = cls(
            key=key,
            name=name,
            description=description,
            default_value=default_value,
        )

        list_organization_setting_definitions_response_200_output_definitions_item.additional_properties = d
        return list_organization_setting_definitions_response_200_output_definitions_item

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
