from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0")


@_attrs_define
class GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0:
    """
    Attributes:
        linkedin_org_id (None | str | Unset):
        linkedin_slug (None | str | Unset):
        crunchbase_slug (None | str | Unset):
        crunchbase_uuid (None | str | Unset):
    """

    linkedin_org_id: None | str | Unset = UNSET
    linkedin_slug: None | str | Unset = UNSET
    crunchbase_slug: None | str | Unset = UNSET
    crunchbase_uuid: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        linkedin_org_id: None | str | Unset
        if isinstance(self.linkedin_org_id, Unset):
            linkedin_org_id = UNSET
        else:
            linkedin_org_id = self.linkedin_org_id

        linkedin_slug: None | str | Unset
        if isinstance(self.linkedin_slug, Unset):
            linkedin_slug = UNSET
        else:
            linkedin_slug = self.linkedin_slug

        crunchbase_slug: None | str | Unset
        if isinstance(self.crunchbase_slug, Unset):
            crunchbase_slug = UNSET
        else:
            crunchbase_slug = self.crunchbase_slug

        crunchbase_uuid: None | str | Unset
        if isinstance(self.crunchbase_uuid, Unset):
            crunchbase_uuid = UNSET
        else:
            crunchbase_uuid = self.crunchbase_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if linkedin_org_id is not UNSET:
            field_dict["linkedin_org_id"] = linkedin_org_id
        if linkedin_slug is not UNSET:
            field_dict["linkedin_slug"] = linkedin_slug
        if crunchbase_slug is not UNSET:
            field_dict["crunchbase_slug"] = crunchbase_slug
        if crunchbase_uuid is not UNSET:
            field_dict["crunchbase_uuid"] = crunchbase_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_linkedin_org_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_org_id = _parse_linkedin_org_id(d.pop("linkedin_org_id", UNSET))

        def _parse_linkedin_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_slug = _parse_linkedin_slug(d.pop("linkedin_slug", UNSET))

        def _parse_crunchbase_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crunchbase_slug = _parse_crunchbase_slug(d.pop("crunchbase_slug", UNSET))

        def _parse_crunchbase_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crunchbase_uuid = _parse_crunchbase_uuid(d.pop("crunchbase_uuid", UNSET))

        get_saved_search_run_companies_response_200_output_companies_item_company_parent_company_type_0 = cls(
            linkedin_org_id=linkedin_org_id,
            linkedin_slug=linkedin_slug,
            crunchbase_slug=crunchbase_slug,
            crunchbase_uuid=crunchbase_uuid,
        )

        get_saved_search_run_companies_response_200_output_companies_item_company_parent_company_type_0.additional_properties = d
        return get_saved_search_run_companies_response_200_output_companies_item_company_parent_company_type_0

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
