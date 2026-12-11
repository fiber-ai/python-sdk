from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_search_response_200_output_data_item_acquired_by_type_0_acquirer_location_type_0 import (
        CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0,
    )


T = TypeVar("T", bound="CompanySearchResponse200OutputDataItemAcquiredByType0")


@_attrs_define
class CompanySearchResponse200OutputDataItemAcquiredByType0:
    """Latest deal that bought this company, with the buyer's details.

    Attributes:
        acquired_on (None | str | Unset):
        price_usd (float | None | Unset):
        acquirer_linkedin_org_id (None | str | Unset):
        acquirer_linkedin_slug (None | str | Unset):
        acquirer_crunchbase_slug (None | str | Unset):
        acquirer_name (None | str | Unset): Company name.
        acquirer_linkedin_url (None | str | Unset): LinkedIn company page URL.
        acquirer_employee_count (float | None | Unset): Estimated number of employees.
        acquirer_domain (None | str | Unset): Primary website domain.
        acquirer_logo_url (None | str | Unset): Company logo URL.
        acquirer_industry (None | str | Unset): Industry, as listed on LinkedIn.
        acquirer_location (CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0 | None | Unset):
            Where the company is based, e.g. to show its country.
    """

    acquired_on: None | str | Unset = UNSET
    price_usd: float | None | Unset = UNSET
    acquirer_linkedin_org_id: None | str | Unset = UNSET
    acquirer_linkedin_slug: None | str | Unset = UNSET
    acquirer_crunchbase_slug: None | str | Unset = UNSET
    acquirer_name: None | str | Unset = UNSET
    acquirer_linkedin_url: None | str | Unset = UNSET
    acquirer_employee_count: float | None | Unset = UNSET
    acquirer_domain: None | str | Unset = UNSET
    acquirer_logo_url: None | str | Unset = UNSET
    acquirer_industry: None | str | Unset = UNSET
    acquirer_location: CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.company_search_response_200_output_data_item_acquired_by_type_0_acquirer_location_type_0 import (
            CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0,  # noqa: PLC0415
        )

        acquired_on: None | str | Unset
        if isinstance(self.acquired_on, Unset):
            acquired_on = UNSET
        else:
            acquired_on = self.acquired_on

        price_usd: float | None | Unset
        if isinstance(self.price_usd, Unset):
            price_usd = UNSET
        else:
            price_usd = self.price_usd

        acquirer_linkedin_org_id: None | str | Unset
        if isinstance(self.acquirer_linkedin_org_id, Unset):
            acquirer_linkedin_org_id = UNSET
        else:
            acquirer_linkedin_org_id = self.acquirer_linkedin_org_id

        acquirer_linkedin_slug: None | str | Unset
        if isinstance(self.acquirer_linkedin_slug, Unset):
            acquirer_linkedin_slug = UNSET
        else:
            acquirer_linkedin_slug = self.acquirer_linkedin_slug

        acquirer_crunchbase_slug: None | str | Unset
        if isinstance(self.acquirer_crunchbase_slug, Unset):
            acquirer_crunchbase_slug = UNSET
        else:
            acquirer_crunchbase_slug = self.acquirer_crunchbase_slug

        acquirer_name: None | str | Unset
        if isinstance(self.acquirer_name, Unset):
            acquirer_name = UNSET
        else:
            acquirer_name = self.acquirer_name

        acquirer_linkedin_url: None | str | Unset
        if isinstance(self.acquirer_linkedin_url, Unset):
            acquirer_linkedin_url = UNSET
        else:
            acquirer_linkedin_url = self.acquirer_linkedin_url

        acquirer_employee_count: float | None | Unset
        if isinstance(self.acquirer_employee_count, Unset):
            acquirer_employee_count = UNSET
        else:
            acquirer_employee_count = self.acquirer_employee_count

        acquirer_domain: None | str | Unset
        if isinstance(self.acquirer_domain, Unset):
            acquirer_domain = UNSET
        else:
            acquirer_domain = self.acquirer_domain

        acquirer_logo_url: None | str | Unset
        if isinstance(self.acquirer_logo_url, Unset):
            acquirer_logo_url = UNSET
        else:
            acquirer_logo_url = self.acquirer_logo_url

        acquirer_industry: None | str | Unset
        if isinstance(self.acquirer_industry, Unset):
            acquirer_industry = UNSET
        else:
            acquirer_industry = self.acquirer_industry

        acquirer_location: dict[str, Any] | None | Unset
        if isinstance(self.acquirer_location, Unset):
            acquirer_location = UNSET
        elif isinstance(
            self.acquirer_location, CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0
        ):
            acquirer_location = self.acquirer_location.to_dict()
        else:
            acquirer_location = self.acquirer_location

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if acquired_on is not UNSET:
            field_dict["acquired_on"] = acquired_on
        if price_usd is not UNSET:
            field_dict["price_usd"] = price_usd
        if acquirer_linkedin_org_id is not UNSET:
            field_dict["acquirer_linkedin_org_id"] = acquirer_linkedin_org_id
        if acquirer_linkedin_slug is not UNSET:
            field_dict["acquirer_linkedin_slug"] = acquirer_linkedin_slug
        if acquirer_crunchbase_slug is not UNSET:
            field_dict["acquirer_crunchbase_slug"] = acquirer_crunchbase_slug
        if acquirer_name is not UNSET:
            field_dict["acquirer_name"] = acquirer_name
        if acquirer_linkedin_url is not UNSET:
            field_dict["acquirer_linkedin_url"] = acquirer_linkedin_url
        if acquirer_employee_count is not UNSET:
            field_dict["acquirer_employee_count"] = acquirer_employee_count
        if acquirer_domain is not UNSET:
            field_dict["acquirer_domain"] = acquirer_domain
        if acquirer_logo_url is not UNSET:
            field_dict["acquirer_logo_url"] = acquirer_logo_url
        if acquirer_industry is not UNSET:
            field_dict["acquirer_industry"] = acquirer_industry
        if acquirer_location is not UNSET:
            field_dict["acquirer_location"] = acquirer_location

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_search_response_200_output_data_item_acquired_by_type_0_acquirer_location_type_0 import (
            CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_acquired_on(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquired_on = _parse_acquired_on(d.pop("acquired_on", UNSET))

        def _parse_price_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_usd = _parse_price_usd(d.pop("price_usd", UNSET))

        def _parse_acquirer_linkedin_org_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquirer_linkedin_org_id = _parse_acquirer_linkedin_org_id(d.pop("acquirer_linkedin_org_id", UNSET))

        def _parse_acquirer_linkedin_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquirer_linkedin_slug = _parse_acquirer_linkedin_slug(d.pop("acquirer_linkedin_slug", UNSET))

        def _parse_acquirer_crunchbase_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquirer_crunchbase_slug = _parse_acquirer_crunchbase_slug(d.pop("acquirer_crunchbase_slug", UNSET))

        def _parse_acquirer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquirer_name = _parse_acquirer_name(d.pop("acquirer_name", UNSET))

        def _parse_acquirer_linkedin_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquirer_linkedin_url = _parse_acquirer_linkedin_url(d.pop("acquirer_linkedin_url", UNSET))

        def _parse_acquirer_employee_count(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        acquirer_employee_count = _parse_acquirer_employee_count(d.pop("acquirer_employee_count", UNSET))

        def _parse_acquirer_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquirer_domain = _parse_acquirer_domain(d.pop("acquirer_domain", UNSET))

        def _parse_acquirer_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquirer_logo_url = _parse_acquirer_logo_url(d.pop("acquirer_logo_url", UNSET))

        def _parse_acquirer_industry(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquirer_industry = _parse_acquirer_industry(d.pop("acquirer_industry", UNSET))

        def _parse_acquirer_location(
            data: object,
        ) -> CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                acquirer_location_type_0 = (
                    CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0.from_dict(data)
                )

                return acquirer_location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CompanySearchResponse200OutputDataItemAcquiredByType0AcquirerLocationType0 | None | Unset, data)

        acquirer_location = _parse_acquirer_location(d.pop("acquirer_location", UNSET))

        company_search_response_200_output_data_item_acquired_by_type_0 = cls(
            acquired_on=acquired_on,
            price_usd=price_usd,
            acquirer_linkedin_org_id=acquirer_linkedin_org_id,
            acquirer_linkedin_slug=acquirer_linkedin_slug,
            acquirer_crunchbase_slug=acquirer_crunchbase_slug,
            acquirer_name=acquirer_name,
            acquirer_linkedin_url=acquirer_linkedin_url,
            acquirer_employee_count=acquirer_employee_count,
            acquirer_domain=acquirer_domain,
            acquirer_logo_url=acquirer_logo_url,
            acquirer_industry=acquirer_industry,
            acquirer_location=acquirer_location,
        )

        company_search_response_200_output_data_item_acquired_by_type_0.additional_properties = d
        return company_search_response_200_output_data_item_acquired_by_type_0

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
