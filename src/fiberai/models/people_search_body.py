from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.people_search_body_current_companies_type_0_item import PeopleSearchBodyCurrentCompaniesType0Item
    from ..models.people_search_body_search_params import PeopleSearchBodySearchParams


T = TypeVar("T", bound="PeopleSearchBody")


@_attrs_define
class PeopleSearchBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        search_params (PeopleSearchBodySearchParams | Unset): Search parameters for people search.
        page_size (int | Unset): The number of profiles to return, if you need to get more results, you can paginate.
            Default: 25.
        cursor (None | str | Unset): A pagination cursor returned from a previous search response. Use this to fetch the
            next page of results.
        current_companies (list[PeopleSearchBodyCurrentCompaniesType0Item] | None | Unset): Filter people by the
            companies they are currently working for. Results include people at every company that can be matched; companies
            that can't be matched are skipped. If none of the companies can be matched, the search returns no results and no
            credits are charged. If a company can't be looked up right now, the request fails with a 503 and no credits are
            charged, so it is safe to retry. A LinkedIn company URL (e.g., 'https://www.linkedin.com/company/stripe/') gives
            the most reliable match. If you want to search over many companies, we suggest using the Combined Search API,
            which is optimized for this use case.
        prospect_exclusion_list_i_ds (list[str] | None | Unset): Filter out people which belong to the given prospect
            exclusion lists
        company_exclusion_list_i_ds (list[str] | None | Unset): Filter out people who work at companies which belong to
            the given company exclusion lists
        include_count (bool | None | Unset): When true, returns an estimated total count of matching prospects in the
            response and charges one additional count credit. The count does not account for exclusion lists.
        strict (bool | None | Unset): When true, the request is rejected with a 400 if it contains fields that are not
            part of this endpoint's schema, at any nesting depth. Use this to catch typos and misplaced fields that would
            otherwise be ignored.
    """

    api_key: str
    search_params: PeopleSearchBodySearchParams | Unset = UNSET
    page_size: int | Unset = 25
    cursor: None | str | Unset = UNSET
    current_companies: list[PeopleSearchBodyCurrentCompaniesType0Item] | None | Unset = UNSET
    prospect_exclusion_list_i_ds: list[str] | None | Unset = UNSET
    company_exclusion_list_i_ds: list[str] | None | Unset = UNSET
    include_count: bool | None | Unset = UNSET
    strict: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        search_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.search_params, Unset):
            search_params = self.search_params.to_dict()

        page_size = self.page_size

        cursor: None | str | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        else:
            cursor = self.cursor

        current_companies: list[dict[str, Any]] | None | Unset
        if isinstance(self.current_companies, Unset):
            current_companies = UNSET
        elif isinstance(self.current_companies, list):
            current_companies = []
            for current_companies_type_0_item_data in self.current_companies:
                current_companies_type_0_item = current_companies_type_0_item_data.to_dict()
                current_companies.append(current_companies_type_0_item)

        else:
            current_companies = self.current_companies

        prospect_exclusion_list_i_ds: list[str] | None | Unset
        if isinstance(self.prospect_exclusion_list_i_ds, Unset):
            prospect_exclusion_list_i_ds = UNSET
        elif isinstance(self.prospect_exclusion_list_i_ds, list):
            prospect_exclusion_list_i_ds = self.prospect_exclusion_list_i_ds

        else:
            prospect_exclusion_list_i_ds = self.prospect_exclusion_list_i_ds

        company_exclusion_list_i_ds: list[str] | None | Unset
        if isinstance(self.company_exclusion_list_i_ds, Unset):
            company_exclusion_list_i_ds = UNSET
        elif isinstance(self.company_exclusion_list_i_ds, list):
            company_exclusion_list_i_ds = self.company_exclusion_list_i_ds

        else:
            company_exclusion_list_i_ds = self.company_exclusion_list_i_ds

        include_count: bool | None | Unset
        if isinstance(self.include_count, Unset):
            include_count = UNSET
        else:
            include_count = self.include_count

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
            }
        )
        if search_params is not UNSET:
            field_dict["searchParams"] = search_params
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if current_companies is not UNSET:
            field_dict["currentCompanies"] = current_companies
        if prospect_exclusion_list_i_ds is not UNSET:
            field_dict["prospectExclusionListIDs"] = prospect_exclusion_list_i_ds
        if company_exclusion_list_i_ds is not UNSET:
            field_dict["companyExclusionListIDs"] = company_exclusion_list_i_ds
        if include_count is not UNSET:
            field_dict["includeCount"] = include_count
        if strict is not UNSET:
            field_dict["strict"] = strict

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.people_search_body_current_companies_type_0_item import PeopleSearchBodyCurrentCompaniesType0Item  # noqa: PLC0415
        from ..models.people_search_body_search_params import PeopleSearchBodySearchParams  # noqa: PLC0415

        d = dict(src_dict)
        api_key = d.pop("apiKey")

        _search_params = d.pop("searchParams", UNSET)
        search_params: PeopleSearchBodySearchParams | Unset
        if isinstance(_search_params, Unset):
            search_params = UNSET
        else:
            search_params = PeopleSearchBodySearchParams.from_dict(_search_params)

        page_size = d.pop("pageSize", UNSET)

        def _parse_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cursor = _parse_cursor(d.pop("cursor", UNSET))

        def _parse_current_companies(data: object) -> list[PeopleSearchBodyCurrentCompaniesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                current_companies_type_0 = []
                _current_companies_type_0 = data
                for current_companies_type_0_item_data in _current_companies_type_0:
                    current_companies_type_0_item = PeopleSearchBodyCurrentCompaniesType0Item.from_dict(
                        current_companies_type_0_item_data
                    )

                    current_companies_type_0.append(current_companies_type_0_item)

                return current_companies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PeopleSearchBodyCurrentCompaniesType0Item] | None | Unset, data)

        current_companies = _parse_current_companies(d.pop("currentCompanies", UNSET))

        def _parse_prospect_exclusion_list_i_ds(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prospect_exclusion_list_i_ds_type_0 = cast(list[str], data)

                return prospect_exclusion_list_i_ds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        prospect_exclusion_list_i_ds = _parse_prospect_exclusion_list_i_ds(d.pop("prospectExclusionListIDs", UNSET))

        def _parse_company_exclusion_list_i_ds(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                company_exclusion_list_i_ds_type_0 = cast(list[str], data)

                return company_exclusion_list_i_ds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        company_exclusion_list_i_ds = _parse_company_exclusion_list_i_ds(d.pop("companyExclusionListIDs", UNSET))

        def _parse_include_count(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_count = _parse_include_count(d.pop("includeCount", UNSET))

        def _parse_strict(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        strict = _parse_strict(d.pop("strict", UNSET))

        people_search_body = cls(
            api_key=api_key,
            search_params=search_params,
            page_size=page_size,
            cursor=cursor,
            current_companies=current_companies,
            prospect_exclusion_list_i_ds=prospect_exclusion_list_i_ds,
            company_exclusion_list_i_ds=company_exclusion_list_i_ds,
            include_count=include_count,
            strict=strict,
        )

        people_search_body.additional_properties = d
        return people_search_body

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
