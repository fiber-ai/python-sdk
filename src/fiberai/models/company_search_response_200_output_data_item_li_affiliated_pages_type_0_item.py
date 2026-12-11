from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_search_response_200_output_data_item_li_affiliated_pages_type_0_item_location_type_0 import (
        CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0,
    )


T = TypeVar("T", bound="CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0Item")


@_attrs_define
class CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0Item:
    """
    Attributes:
        linkedin_page_id (str): The LinkedIn page ID as listed on this company. Can be a legacy negative ID; use
            `li_org_id` to identify the company.
        li_org_id (None | str | Unset): LinkedIn organization ID of the related company. Null when the company was not
            found.
        name (None | str | Unset): Company name.
        linkedin_slug (None | str | Unset): LinkedIn company page slug.
        linkedin_url (None | str | Unset): LinkedIn company page URL.
        crunchbase_slug (None | str | Unset): Crunchbase slug.
        employee_count (float | None | Unset): Estimated number of employees.
        domain (None | str | Unset): Primary website domain.
        logo_url (None | str | Unset): Company logo URL.
        industry (None | str | Unset): Industry, as listed on LinkedIn.
        location (CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0 | None | Unset): Where
            the company is based, e.g. to show its country.
    """

    linkedin_page_id: str
    li_org_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    linkedin_slug: None | str | Unset = UNSET
    linkedin_url: None | str | Unset = UNSET
    crunchbase_slug: None | str | Unset = UNSET
    employee_count: float | None | Unset = UNSET
    domain: None | str | Unset = UNSET
    logo_url: None | str | Unset = UNSET
    industry: None | str | Unset = UNSET
    location: CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.company_search_response_200_output_data_item_li_affiliated_pages_type_0_item_location_type_0 import (
            CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0,  # noqa: PLC0415
        )

        linkedin_page_id = self.linkedin_page_id

        li_org_id: None | str | Unset
        if isinstance(self.li_org_id, Unset):
            li_org_id = UNSET
        else:
            li_org_id = self.li_org_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        linkedin_slug: None | str | Unset
        if isinstance(self.linkedin_slug, Unset):
            linkedin_slug = UNSET
        else:
            linkedin_slug = self.linkedin_slug

        linkedin_url: None | str | Unset
        if isinstance(self.linkedin_url, Unset):
            linkedin_url = UNSET
        else:
            linkedin_url = self.linkedin_url

        crunchbase_slug: None | str | Unset
        if isinstance(self.crunchbase_slug, Unset):
            crunchbase_slug = UNSET
        else:
            crunchbase_slug = self.crunchbase_slug

        employee_count: float | None | Unset
        if isinstance(self.employee_count, Unset):
            employee_count = UNSET
        else:
            employee_count = self.employee_count

        domain: None | str | Unset
        if isinstance(self.domain, Unset):
            domain = UNSET
        else:
            domain = self.domain

        logo_url: None | str | Unset
        if isinstance(self.logo_url, Unset):
            logo_url = UNSET
        else:
            logo_url = self.logo_url

        industry: None | str | Unset
        if isinstance(self.industry, Unset):
            industry = UNSET
        else:
            industry = self.industry

        location: dict[str, Any] | None | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        elif isinstance(self.location, CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0):
            location = self.location.to_dict()
        else:
            location = self.location

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "linkedin_page_id": linkedin_page_id,
            }
        )
        if li_org_id is not UNSET:
            field_dict["li_org_id"] = li_org_id
        if name is not UNSET:
            field_dict["name"] = name
        if linkedin_slug is not UNSET:
            field_dict["linkedin_slug"] = linkedin_slug
        if linkedin_url is not UNSET:
            field_dict["linkedin_url"] = linkedin_url
        if crunchbase_slug is not UNSET:
            field_dict["crunchbase_slug"] = crunchbase_slug
        if employee_count is not UNSET:
            field_dict["employee_count"] = employee_count
        if domain is not UNSET:
            field_dict["domain"] = domain
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if industry is not UNSET:
            field_dict["industry"] = industry
        if location is not UNSET:
            field_dict["location"] = location

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_search_response_200_output_data_item_li_affiliated_pages_type_0_item_location_type_0 import (
            CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        linkedin_page_id = d.pop("linkedin_page_id")

        def _parse_li_org_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        li_org_id = _parse_li_org_id(d.pop("li_org_id", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_linkedin_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_slug = _parse_linkedin_slug(d.pop("linkedin_slug", UNSET))

        def _parse_linkedin_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_url = _parse_linkedin_url(d.pop("linkedin_url", UNSET))

        def _parse_crunchbase_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crunchbase_slug = _parse_crunchbase_slug(d.pop("crunchbase_slug", UNSET))

        def _parse_employee_count(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        employee_count = _parse_employee_count(d.pop("employee_count", UNSET))

        def _parse_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain = _parse_domain(d.pop("domain", UNSET))

        def _parse_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_url = _parse_logo_url(d.pop("logo_url", UNSET))

        def _parse_industry(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        industry = _parse_industry(d.pop("industry", UNSET))

        def _parse_location(
            data: object,
        ) -> CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_type_0 = (
                    CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0.from_dict(data)
                )

                return location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CompanySearchResponse200OutputDataItemLiAffiliatedPagesType0ItemLocationType0 | None | Unset, data
            )

        location = _parse_location(d.pop("location", UNSET))

        company_search_response_200_output_data_item_li_affiliated_pages_type_0_item = cls(
            linkedin_page_id=linkedin_page_id,
            li_org_id=li_org_id,
            name=name,
            linkedin_slug=linkedin_slug,
            linkedin_url=linkedin_url,
            crunchbase_slug=crunchbase_slug,
            employee_count=employee_count,
            domain=domain,
            logo_url=logo_url,
            industry=industry,
            location=location,
        )

        company_search_response_200_output_data_item_li_affiliated_pages_type_0_item.additional_properties = d
        return company_search_response_200_output_data_item_li_affiliated_pages_type_0_item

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
