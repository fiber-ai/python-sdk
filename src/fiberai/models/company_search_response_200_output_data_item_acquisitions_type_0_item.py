from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_search_response_200_output_data_item_acquisitions_type_0_item_acquiree_location_type_0 import (
        CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0,
    )


T = TypeVar("T", bound="CompanySearchResponse200OutputDataItemAcquisitionsType0Item")


@_attrs_define
class CompanySearchResponse200OutputDataItemAcquisitionsType0Item:
    """
    Attributes:
        price_usd (float | None | Unset):
        acquiree_name (None | str | Unset):
        acquisition_date (None | str | Unset):
        acquiree_linkedin_org_id (None | str | Unset):
        acquiree_linkedin_slug (None | str | Unset):
        acquiree_crunchbase_slug (None | str | Unset):
        acquiree_crunchbase_uuid (None | str | Unset):
        acquiree_linkedin_url (None | str | Unset): LinkedIn company page URL.
        acquiree_employee_count (float | None | Unset): Estimated number of employees.
        acquiree_domain (None | str | Unset): Primary website domain.
        acquiree_logo_url (None | str | Unset): Company logo URL.
        acquiree_industry (None | str | Unset): Industry, as listed on LinkedIn.
        acquiree_location (CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0 | None |
            Unset): Where the company is based, e.g. to show its country.
    """

    price_usd: float | None | Unset = UNSET
    acquiree_name: None | str | Unset = UNSET
    acquisition_date: None | str | Unset = UNSET
    acquiree_linkedin_org_id: None | str | Unset = UNSET
    acquiree_linkedin_slug: None | str | Unset = UNSET
    acquiree_crunchbase_slug: None | str | Unset = UNSET
    acquiree_crunchbase_uuid: None | str | Unset = UNSET
    acquiree_linkedin_url: None | str | Unset = UNSET
    acquiree_employee_count: float | None | Unset = UNSET
    acquiree_domain: None | str | Unset = UNSET
    acquiree_logo_url: None | str | Unset = UNSET
    acquiree_industry: None | str | Unset = UNSET
    acquiree_location: (
        CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0 | None | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.company_search_response_200_output_data_item_acquisitions_type_0_item_acquiree_location_type_0 import (
            CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0,  # noqa: PLC0415
        )

        price_usd: float | None | Unset
        if isinstance(self.price_usd, Unset):
            price_usd = UNSET
        else:
            price_usd = self.price_usd

        acquiree_name: None | str | Unset
        if isinstance(self.acquiree_name, Unset):
            acquiree_name = UNSET
        else:
            acquiree_name = self.acquiree_name

        acquisition_date: None | str | Unset
        if isinstance(self.acquisition_date, Unset):
            acquisition_date = UNSET
        else:
            acquisition_date = self.acquisition_date

        acquiree_linkedin_org_id: None | str | Unset
        if isinstance(self.acquiree_linkedin_org_id, Unset):
            acquiree_linkedin_org_id = UNSET
        else:
            acquiree_linkedin_org_id = self.acquiree_linkedin_org_id

        acquiree_linkedin_slug: None | str | Unset
        if isinstance(self.acquiree_linkedin_slug, Unset):
            acquiree_linkedin_slug = UNSET
        else:
            acquiree_linkedin_slug = self.acquiree_linkedin_slug

        acquiree_crunchbase_slug: None | str | Unset
        if isinstance(self.acquiree_crunchbase_slug, Unset):
            acquiree_crunchbase_slug = UNSET
        else:
            acquiree_crunchbase_slug = self.acquiree_crunchbase_slug

        acquiree_crunchbase_uuid: None | str | Unset
        if isinstance(self.acquiree_crunchbase_uuid, Unset):
            acquiree_crunchbase_uuid = UNSET
        else:
            acquiree_crunchbase_uuid = self.acquiree_crunchbase_uuid

        acquiree_linkedin_url: None | str | Unset
        if isinstance(self.acquiree_linkedin_url, Unset):
            acquiree_linkedin_url = UNSET
        else:
            acquiree_linkedin_url = self.acquiree_linkedin_url

        acquiree_employee_count: float | None | Unset
        if isinstance(self.acquiree_employee_count, Unset):
            acquiree_employee_count = UNSET
        else:
            acquiree_employee_count = self.acquiree_employee_count

        acquiree_domain: None | str | Unset
        if isinstance(self.acquiree_domain, Unset):
            acquiree_domain = UNSET
        else:
            acquiree_domain = self.acquiree_domain

        acquiree_logo_url: None | str | Unset
        if isinstance(self.acquiree_logo_url, Unset):
            acquiree_logo_url = UNSET
        else:
            acquiree_logo_url = self.acquiree_logo_url

        acquiree_industry: None | str | Unset
        if isinstance(self.acquiree_industry, Unset):
            acquiree_industry = UNSET
        else:
            acquiree_industry = self.acquiree_industry

        acquiree_location: dict[str, Any] | None | Unset
        if isinstance(self.acquiree_location, Unset):
            acquiree_location = UNSET
        elif isinstance(
            self.acquiree_location, CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0
        ):
            acquiree_location = self.acquiree_location.to_dict()
        else:
            acquiree_location = self.acquiree_location

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if price_usd is not UNSET:
            field_dict["price_usd"] = price_usd
        if acquiree_name is not UNSET:
            field_dict["acquiree_name"] = acquiree_name
        if acquisition_date is not UNSET:
            field_dict["acquisition_date"] = acquisition_date
        if acquiree_linkedin_org_id is not UNSET:
            field_dict["acquiree_linkedin_org_id"] = acquiree_linkedin_org_id
        if acquiree_linkedin_slug is not UNSET:
            field_dict["acquiree_linkedin_slug"] = acquiree_linkedin_slug
        if acquiree_crunchbase_slug is not UNSET:
            field_dict["acquiree_crunchbase_slug"] = acquiree_crunchbase_slug
        if acquiree_crunchbase_uuid is not UNSET:
            field_dict["acquiree_crunchbase_uuid"] = acquiree_crunchbase_uuid
        if acquiree_linkedin_url is not UNSET:
            field_dict["acquiree_linkedin_url"] = acquiree_linkedin_url
        if acquiree_employee_count is not UNSET:
            field_dict["acquiree_employee_count"] = acquiree_employee_count
        if acquiree_domain is not UNSET:
            field_dict["acquiree_domain"] = acquiree_domain
        if acquiree_logo_url is not UNSET:
            field_dict["acquiree_logo_url"] = acquiree_logo_url
        if acquiree_industry is not UNSET:
            field_dict["acquiree_industry"] = acquiree_industry
        if acquiree_location is not UNSET:
            field_dict["acquiree_location"] = acquiree_location

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_search_response_200_output_data_item_acquisitions_type_0_item_acquiree_location_type_0 import (
            CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_price_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_usd = _parse_price_usd(d.pop("price_usd", UNSET))

        def _parse_acquiree_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_name = _parse_acquiree_name(d.pop("acquiree_name", UNSET))

        def _parse_acquisition_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquisition_date = _parse_acquisition_date(d.pop("acquisition_date", UNSET))

        def _parse_acquiree_linkedin_org_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_linkedin_org_id = _parse_acquiree_linkedin_org_id(d.pop("acquiree_linkedin_org_id", UNSET))

        def _parse_acquiree_linkedin_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_linkedin_slug = _parse_acquiree_linkedin_slug(d.pop("acquiree_linkedin_slug", UNSET))

        def _parse_acquiree_crunchbase_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_crunchbase_slug = _parse_acquiree_crunchbase_slug(d.pop("acquiree_crunchbase_slug", UNSET))

        def _parse_acquiree_crunchbase_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_crunchbase_uuid = _parse_acquiree_crunchbase_uuid(d.pop("acquiree_crunchbase_uuid", UNSET))

        def _parse_acquiree_linkedin_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_linkedin_url = _parse_acquiree_linkedin_url(d.pop("acquiree_linkedin_url", UNSET))

        def _parse_acquiree_employee_count(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        acquiree_employee_count = _parse_acquiree_employee_count(d.pop("acquiree_employee_count", UNSET))

        def _parse_acquiree_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_domain = _parse_acquiree_domain(d.pop("acquiree_domain", UNSET))

        def _parse_acquiree_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_logo_url = _parse_acquiree_logo_url(d.pop("acquiree_logo_url", UNSET))

        def _parse_acquiree_industry(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquiree_industry = _parse_acquiree_industry(d.pop("acquiree_industry", UNSET))

        def _parse_acquiree_location(
            data: object,
        ) -> CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                acquiree_location_type_0 = (
                    CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0.from_dict(data)
                )

                return acquiree_location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CompanySearchResponse200OutputDataItemAcquisitionsType0ItemAcquireeLocationType0 | None | Unset, data
            )

        acquiree_location = _parse_acquiree_location(d.pop("acquiree_location", UNSET))

        company_search_response_200_output_data_item_acquisitions_type_0_item = cls(
            price_usd=price_usd,
            acquiree_name=acquiree_name,
            acquisition_date=acquisition_date,
            acquiree_linkedin_org_id=acquiree_linkedin_org_id,
            acquiree_linkedin_slug=acquiree_linkedin_slug,
            acquiree_crunchbase_slug=acquiree_crunchbase_slug,
            acquiree_crunchbase_uuid=acquiree_crunchbase_uuid,
            acquiree_linkedin_url=acquiree_linkedin_url,
            acquiree_employee_count=acquiree_employee_count,
            acquiree_domain=acquiree_domain,
            acquiree_logo_url=acquiree_logo_url,
            acquiree_industry=acquiree_industry,
            acquiree_location=acquiree_location,
        )

        company_search_response_200_output_data_item_acquisitions_type_0_item.additional_properties = d
        return company_search_response_200_output_data_item_acquisitions_type_0_item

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
