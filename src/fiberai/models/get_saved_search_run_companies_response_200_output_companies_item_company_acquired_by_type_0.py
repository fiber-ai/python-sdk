from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0")


@_attrs_define
class GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0:
    """
    Attributes:
        acquired_on (None | str | Unset):
        price_usd (float | None | Unset):
        acquirer_linkedin_org_id (None | str | Unset):
        acquirer_linkedin_slug (None | str | Unset):
        acquirer_crunchbase_slug (None | str | Unset):
    """

    acquired_on: None | str | Unset = UNSET
    price_usd: float | None | Unset = UNSET
    acquirer_linkedin_org_id: None | str | Unset = UNSET
    acquirer_linkedin_slug: None | str | Unset = UNSET
    acquirer_crunchbase_slug: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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

        get_saved_search_run_companies_response_200_output_companies_item_company_acquired_by_type_0 = cls(
            acquired_on=acquired_on,
            price_usd=price_usd,
            acquirer_linkedin_org_id=acquirer_linkedin_org_id,
            acquirer_linkedin_slug=acquirer_linkedin_slug,
            acquirer_crunchbase_slug=acquirer_crunchbase_slug,
        )

        get_saved_search_run_companies_response_200_output_companies_item_company_acquired_by_type_0.additional_properties = d
        return get_saved_search_run_companies_response_200_output_companies_item_company_acquired_by_type_0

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
