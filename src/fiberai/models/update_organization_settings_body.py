from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.update_organization_settings_body_settings import UpdateOrganizationSettingsBodySettings


T = TypeVar("T", bound="UpdateOrganizationSettingsBody")


@_attrs_define
class UpdateOrganizationSettingsBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        settings (UpdateOrganizationSettingsBodySettings): The settings to change, each with its new value. Settings you
            leave out keep their current value.
    """

    api_key: str
    settings: UpdateOrganizationSettingsBodySettings
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        settings = self.settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "apiKey": api_key,
                "settings": settings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_organization_settings_body_settings import UpdateOrganizationSettingsBodySettings  # noqa: PLC0415

        d = dict(src_dict)
        api_key = d.pop("apiKey")

        settings = UpdateOrganizationSettingsBodySettings.from_dict(d.pop("settings"))

        update_organization_settings_body = cls(
            api_key=api_key,
            settings=settings,
        )

        update_organization_settings_body.additional_properties = d
        return update_organization_settings_body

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
