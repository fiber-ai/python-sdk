from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_search_body_search_params import CompanySearchBodySearchParams


T = TypeVar("T", bound="CompanySearchBody")


@_attrs_define
class CompanySearchBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        search_params (CompanySearchBodySearchParams): Search parameters for company search API.
        page_size (int | Unset): The number of companies to return per page. Default: 25.
        cursor (None | str | Unset): A pagination cursor returned from a previous search response. Use this to fetch the
            next page of results.
        company_exclusion_list_i_ds (list[str] | Unset): The IDs of company exclusion lists to filter out matching
            companies.
        include_count (bool | None | Unset): When true, returns an estimated total count of matching companies in the
            response and charges one additional count credit. The count does not account for exclusion lists.
        include_matches (bool | None | Unset): When true, each company also carries a `matches` block with a capped
            sample of the people and job postings behind its filters, plus the total count.
        strict (bool | None | Unset): When true, the request is rejected with a 400 if it contains fields that are not
            part of this endpoint's schema, at any nesting depth. Use this to catch typos and misplaced fields that would
            otherwise be ignored.
    """

    api_key: str
    search_params: CompanySearchBodySearchParams
    page_size: int | Unset = 25
    cursor: None | str | Unset = UNSET
    company_exclusion_list_i_ds: list[str] | Unset = UNSET
    include_count: bool | None | Unset = UNSET
    include_matches: bool | None | Unset = UNSET
    strict: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        search_params = self.search_params.to_dict()

        page_size = self.page_size

        cursor: None | str | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        else:
            cursor = self.cursor

        company_exclusion_list_i_ds: list[str] | Unset = UNSET
        if not isinstance(self.company_exclusion_list_i_ds, Unset):
            company_exclusion_list_i_ds = self.company_exclusion_list_i_ds

        include_count: bool | None | Unset
        if isinstance(self.include_count, Unset):
            include_count = UNSET
        else:
            include_count = self.include_count

        include_matches: bool | None | Unset
        if isinstance(self.include_matches, Unset):
            include_matches = UNSET
        else:
            include_matches = self.include_matches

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
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if company_exclusion_list_i_ds is not UNSET:
            field_dict["companyExclusionListIDs"] = company_exclusion_list_i_ds
        if include_count is not UNSET:
            field_dict["includeCount"] = include_count
        if include_matches is not UNSET:
            field_dict["includeMatches"] = include_matches
        if strict is not UNSET:
            field_dict["strict"] = strict

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_search_body_search_params import CompanySearchBodySearchParams  # noqa: PLC0415

        d = dict(src_dict)
        api_key = d.pop("apiKey")

        search_params = CompanySearchBodySearchParams.from_dict(d.pop("searchParams"))

        page_size = d.pop("pageSize", UNSET)

        def _parse_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cursor = _parse_cursor(d.pop("cursor", UNSET))

        company_exclusion_list_i_ds = cast(list[str], d.pop("companyExclusionListIDs", UNSET))

        def _parse_include_count(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_count = _parse_include_count(d.pop("includeCount", UNSET))

        def _parse_include_matches(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_matches = _parse_include_matches(d.pop("includeMatches", UNSET))

        def _parse_strict(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        strict = _parse_strict(d.pop("strict", UNSET))

        company_search_body = cls(
            api_key=api_key,
            search_params=search_params,
            page_size=page_size,
            cursor=cursor,
            company_exclusion_list_i_ds=company_exclusion_list_i_ds,
            include_count=include_count,
            include_matches=include_matches,
            strict=strict,
        )

        company_search_body.additional_properties = d
        return company_search_body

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
