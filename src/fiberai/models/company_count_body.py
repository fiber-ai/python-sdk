from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_count_body_search_params import CompanyCountBodySearchParams


T = TypeVar("T", bound="CompanyCountBody")


@_attrs_define
class CompanyCountBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        search_params (CompanyCountBodySearchParams): Search parameters for company search API.
        company_exclusion_list_i_ds (list[str] | Unset): The IDs of company exclusion lists to filter out matching
            companies.
        strict (bool | None | Unset): When true, the request is rejected with a 400 if it contains fields that are not
            part of this endpoint's schema, at any nesting depth. Use this to catch typos and misplaced fields that would
            otherwise be ignored.
    """

    api_key: str
    search_params: CompanyCountBodySearchParams
    company_exclusion_list_i_ds: list[str] | Unset = UNSET
    strict: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        search_params = self.search_params.to_dict()

        company_exclusion_list_i_ds: list[str] | Unset = UNSET
        if not isinstance(self.company_exclusion_list_i_ds, Unset):
            company_exclusion_list_i_ds = self.company_exclusion_list_i_ds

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
                "searchParams": search_params,
            }
        )
        if company_exclusion_list_i_ds is not UNSET:
            field_dict["companyExclusionListIDs"] = company_exclusion_list_i_ds
        if strict is not UNSET:
            field_dict["strict"] = strict

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_count_body_search_params import CompanyCountBodySearchParams  # noqa: PLC0415

        d = dict(src_dict)
        api_key = d.pop("apiKey")

        search_params = CompanyCountBodySearchParams.from_dict(d.pop("searchParams"))

        company_exclusion_list_i_ds = cast(list[str], d.pop("companyExclusionListIDs", UNSET))

        def _parse_strict(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        strict = _parse_strict(d.pop("strict", UNSET))

        company_count_body = cls(
            api_key=api_key,
            search_params=search_params,
            company_exclusion_list_i_ds=company_exclusion_list_i_ds,
            strict=strict,
        )

        company_count_body.additional_properties = d
        return company_count_body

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
