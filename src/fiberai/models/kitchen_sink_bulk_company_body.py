from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.kitchen_sink_bulk_company_body_companies_item import KitchenSinkBulkCompanyBodyCompaniesItem


T = TypeVar("T", bound="KitchenSinkBulkCompanyBody")


@_attrs_define
class KitchenSinkBulkCompanyBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        companies (list[KitchenSinkBulkCompanyBodyCompaniesItem]):
        strict (bool | None | Unset): When true, the request is rejected with a 400 if it contains fields that are not
            part of this endpoint's schema, at any nesting depth. Use this to catch typos and misplaced fields that would
            otherwise be ignored.
    """

    api_key: str
    companies: list[KitchenSinkBulkCompanyBodyCompaniesItem]
    strict: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        companies = []
        for companies_item_data in self.companies:
            companies_item = companies_item_data.to_dict()
            companies.append(companies_item)

        strict: bool | None | Unset
        if isinstance(self.strict, Unset):
            strict = UNSET
        else:
            strict = self.strict

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "apiKey": api_key,
                "companies": companies,
            }
        )
        if strict is not UNSET:
            field_dict["strict"] = strict

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kitchen_sink_bulk_company_body_companies_item import KitchenSinkBulkCompanyBodyCompaniesItem  # noqa: PLC0415

        d = dict(src_dict)
        api_key = d.pop("apiKey")

        companies = []
        _companies = d.pop("companies")
        for companies_item_data in _companies:
            companies_item = KitchenSinkBulkCompanyBodyCompaniesItem.from_dict(companies_item_data)

            companies.append(companies_item)

        def _parse_strict(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        strict = _parse_strict(d.pop("strict", UNSET))

        kitchen_sink_bulk_company_body = cls(
            api_key=api_key,
            companies=companies,
            strict=strict,
        )

        kitchen_sink_bulk_company_body.additional_properties = d
        return kitchen_sink_bulk_company_body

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
