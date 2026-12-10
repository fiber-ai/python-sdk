from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_company_type_type_1 import (
    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType1,
)
from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_company_type_type_2_type_1 import (
    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType2Type1,
)
from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_company_type_type_3_type_1 import (
    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType3Type1,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_headquarters_type_0 import (
        PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0,
    )
    from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_historical_headcount_type_0 import (
        PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0,
    )
    from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_industries_type_0_item import (
        PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0IndustriesType0Item,
    )
    from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_inferred_location_type_0 import (
        PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0,
    )
    from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_locations_stats_type_0 import (
        PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0,
    )
    from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_locations_type_0_item import (
        PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsType0Item,
    )


T = TypeVar("T", bound="PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0")


@_attrs_define
class PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0:
    """Enriched company data. Present only when type is company and status is COMPLETED.

    Attributes:
        slug (str):
        headline (None | str | Unset):
        description (None | str | Unset):
        employee_count (float | None | Unset):
        follower_count (float | None | Unset):
        founded_year (float | None | Unset):
        industries (list[PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0IndustriesType0Item] | None |
            Unset):
        inferred_location (None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0 |
            Unset):
        linkedin_url (None | str | Unset):
        locations (list[PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsType0Item] | None | Unset):
        naics_codes (list[str] | None | Unset):
        name (None | str | Unset):
        org_id (None | str | Unset):
        specialties (list[str] | None | Unset):
        ticker (None | str | Unset):
        type_ (None | str | Unset):
        domain (None | str | Unset):
        website (None | str | Unset):
        est_employee_count_lower_bound (float | None | Unset):
        est_employee_count_upper_bound (float | None | Unset):
        standardized_industries (list[str] | None | Unset):
        locations_stats (None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0 | Unset):
        logo_url (None | str | Unset):
        historical_headcount (None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0
            | Unset):
        hero_image_url (None | str | Unset):
        similar_page_ids (list[str] | None | Unset):
        affiliated_page_ids (list[str] | None | Unset):
        showcase_page_ids (list[str] | None | Unset):
        is_showcase (bool | None | Unset):
        headquarters (None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0 | Unset):
            Structured primary office. Null when no office is known.
        button_label (None | str | Unset):
        button_url (None | str | Unset):
        is_auto_generated (bool | None | Unset):
        is_claimable (bool | None | Unset):
        is_verified (bool | None | Unset):
        is_messaging_enabled (bool | None | Unset):
        jobs_url (None | str | Unset):
        phone_numbers (list[str] | None | Unset):
        revenue_usd_lower_bound (None | str | Unset):
        revenue_usd_upper_bound (None | str | Unset):
        company_type (None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType1 |
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType2Type1 |
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType3Type1 | Unset):
    """

    slug: str
    headline: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    employee_count: float | None | Unset = UNSET
    follower_count: float | None | Unset = UNSET
    founded_year: float | None | Unset = UNSET
    industries: list[PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0IndustriesType0Item] | None | Unset = (
        UNSET
    )
    inferred_location: (
        None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0 | Unset
    ) = UNSET
    linkedin_url: None | str | Unset = UNSET
    locations: list[PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsType0Item] | None | Unset = (
        UNSET
    )
    naics_codes: list[str] | None | Unset = UNSET
    name: None | str | Unset = UNSET
    org_id: None | str | Unset = UNSET
    specialties: list[str] | None | Unset = UNSET
    ticker: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    domain: None | str | Unset = UNSET
    website: None | str | Unset = UNSET
    est_employee_count_lower_bound: float | None | Unset = UNSET
    est_employee_count_upper_bound: float | None | Unset = UNSET
    standardized_industries: list[str] | None | Unset = UNSET
    locations_stats: None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0 | Unset = (
        UNSET
    )
    logo_url: None | str | Unset = UNSET
    historical_headcount: (
        None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0 | Unset
    ) = UNSET
    hero_image_url: None | str | Unset = UNSET
    similar_page_ids: list[str] | None | Unset = UNSET
    affiliated_page_ids: list[str] | None | Unset = UNSET
    showcase_page_ids: list[str] | None | Unset = UNSET
    is_showcase: bool | None | Unset = UNSET
    headquarters: None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0 | Unset = UNSET
    button_label: None | str | Unset = UNSET
    button_url: None | str | Unset = UNSET
    is_auto_generated: bool | None | Unset = UNSET
    is_claimable: bool | None | Unset = UNSET
    is_verified: bool | None | Unset = UNSET
    is_messaging_enabled: bool | None | Unset = UNSET
    jobs_url: None | str | Unset = UNSET
    phone_numbers: list[str] | None | Unset = UNSET
    revenue_usd_lower_bound: None | str | Unset = UNSET
    revenue_usd_upper_bound: None | str | Unset = UNSET
    company_type: (
        None
        | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType1
        | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType2Type1
        | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType3Type1
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_headquarters_type_0 import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0,  # noqa: PLC0415
        )
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_historical_headcount_type_0 import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0,  # noqa: PLC0415
        )
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_inferred_location_type_0 import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0,  # noqa: PLC0415
        )
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_locations_stats_type_0 import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0,  # noqa: PLC0415
        )

        slug = self.slug

        headline: None | str | Unset
        if isinstance(self.headline, Unset):
            headline = UNSET
        else:
            headline = self.headline

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        employee_count: float | None | Unset
        if isinstance(self.employee_count, Unset):
            employee_count = UNSET
        else:
            employee_count = self.employee_count

        follower_count: float | None | Unset
        if isinstance(self.follower_count, Unset):
            follower_count = UNSET
        else:
            follower_count = self.follower_count

        founded_year: float | None | Unset
        if isinstance(self.founded_year, Unset):
            founded_year = UNSET
        else:
            founded_year = self.founded_year

        industries: list[dict[str, Any]] | None | Unset
        if isinstance(self.industries, Unset):
            industries = UNSET
        elif isinstance(self.industries, list):
            industries = []
            for industries_type_0_item_data in self.industries:
                industries_type_0_item = industries_type_0_item_data.to_dict()
                industries.append(industries_type_0_item)

        else:
            industries = self.industries

        inferred_location: dict[str, Any] | None | Unset
        if isinstance(self.inferred_location, Unset):
            inferred_location = UNSET
        elif isinstance(
            self.inferred_location, PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0
        ):
            inferred_location = self.inferred_location.to_dict()
        else:
            inferred_location = self.inferred_location

        linkedin_url: None | str | Unset
        if isinstance(self.linkedin_url, Unset):
            linkedin_url = UNSET
        else:
            linkedin_url = self.linkedin_url

        locations: list[dict[str, Any]] | None | Unset
        if isinstance(self.locations, Unset):
            locations = UNSET
        elif isinstance(self.locations, list):
            locations = []
            for locations_type_0_item_data in self.locations:
                locations_type_0_item = locations_type_0_item_data.to_dict()
                locations.append(locations_type_0_item)

        else:
            locations = self.locations

        naics_codes: list[str] | None | Unset
        if isinstance(self.naics_codes, Unset):
            naics_codes = UNSET
        elif isinstance(self.naics_codes, list):
            naics_codes = self.naics_codes

        else:
            naics_codes = self.naics_codes

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        org_id: None | str | Unset
        if isinstance(self.org_id, Unset):
            org_id = UNSET
        else:
            org_id = self.org_id

        specialties: list[str] | None | Unset
        if isinstance(self.specialties, Unset):
            specialties = UNSET
        elif isinstance(self.specialties, list):
            specialties = self.specialties

        else:
            specialties = self.specialties

        ticker: None | str | Unset
        if isinstance(self.ticker, Unset):
            ticker = UNSET
        else:
            ticker = self.ticker

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        domain: None | str | Unset
        if isinstance(self.domain, Unset):
            domain = UNSET
        else:
            domain = self.domain

        website: None | str | Unset
        if isinstance(self.website, Unset):
            website = UNSET
        else:
            website = self.website

        est_employee_count_lower_bound: float | None | Unset
        if isinstance(self.est_employee_count_lower_bound, Unset):
            est_employee_count_lower_bound = UNSET
        else:
            est_employee_count_lower_bound = self.est_employee_count_lower_bound

        est_employee_count_upper_bound: float | None | Unset
        if isinstance(self.est_employee_count_upper_bound, Unset):
            est_employee_count_upper_bound = UNSET
        else:
            est_employee_count_upper_bound = self.est_employee_count_upper_bound

        standardized_industries: list[str] | None | Unset
        if isinstance(self.standardized_industries, Unset):
            standardized_industries = UNSET
        elif isinstance(self.standardized_industries, list):
            standardized_industries = self.standardized_industries

        else:
            standardized_industries = self.standardized_industries

        locations_stats: dict[str, Any] | None | Unset
        if isinstance(self.locations_stats, Unset):
            locations_stats = UNSET
        elif isinstance(
            self.locations_stats, PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0
        ):
            locations_stats = self.locations_stats.to_dict()
        else:
            locations_stats = self.locations_stats

        logo_url: None | str | Unset
        if isinstance(self.logo_url, Unset):
            logo_url = UNSET
        else:
            logo_url = self.logo_url

        historical_headcount: dict[str, Any] | None | Unset
        if isinstance(self.historical_headcount, Unset):
            historical_headcount = UNSET
        elif isinstance(
            self.historical_headcount,
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0,
        ):
            historical_headcount = self.historical_headcount.to_dict()
        else:
            historical_headcount = self.historical_headcount

        hero_image_url: None | str | Unset
        if isinstance(self.hero_image_url, Unset):
            hero_image_url = UNSET
        else:
            hero_image_url = self.hero_image_url

        similar_page_ids: list[str] | None | Unset
        if isinstance(self.similar_page_ids, Unset):
            similar_page_ids = UNSET
        elif isinstance(self.similar_page_ids, list):
            similar_page_ids = self.similar_page_ids

        else:
            similar_page_ids = self.similar_page_ids

        affiliated_page_ids: list[str] | None | Unset
        if isinstance(self.affiliated_page_ids, Unset):
            affiliated_page_ids = UNSET
        elif isinstance(self.affiliated_page_ids, list):
            affiliated_page_ids = self.affiliated_page_ids

        else:
            affiliated_page_ids = self.affiliated_page_ids

        showcase_page_ids: list[str] | None | Unset
        if isinstance(self.showcase_page_ids, Unset):
            showcase_page_ids = UNSET
        elif isinstance(self.showcase_page_ids, list):
            showcase_page_ids = self.showcase_page_ids

        else:
            showcase_page_ids = self.showcase_page_ids

        is_showcase: bool | None | Unset
        if isinstance(self.is_showcase, Unset):
            is_showcase = UNSET
        else:
            is_showcase = self.is_showcase

        headquarters: dict[str, Any] | None | Unset
        if isinstance(self.headquarters, Unset):
            headquarters = UNSET
        elif isinstance(
            self.headquarters, PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0
        ):
            headquarters = self.headquarters.to_dict()
        else:
            headquarters = self.headquarters

        button_label: None | str | Unset
        if isinstance(self.button_label, Unset):
            button_label = UNSET
        else:
            button_label = self.button_label

        button_url: None | str | Unset
        if isinstance(self.button_url, Unset):
            button_url = UNSET
        else:
            button_url = self.button_url

        is_auto_generated: bool | None | Unset
        if isinstance(self.is_auto_generated, Unset):
            is_auto_generated = UNSET
        else:
            is_auto_generated = self.is_auto_generated

        is_claimable: bool | None | Unset
        if isinstance(self.is_claimable, Unset):
            is_claimable = UNSET
        else:
            is_claimable = self.is_claimable

        is_verified: bool | None | Unset
        if isinstance(self.is_verified, Unset):
            is_verified = UNSET
        else:
            is_verified = self.is_verified

        is_messaging_enabled: bool | None | Unset
        if isinstance(self.is_messaging_enabled, Unset):
            is_messaging_enabled = UNSET
        else:
            is_messaging_enabled = self.is_messaging_enabled

        jobs_url: None | str | Unset
        if isinstance(self.jobs_url, Unset):
            jobs_url = UNSET
        else:
            jobs_url = self.jobs_url

        phone_numbers: list[str] | None | Unset
        if isinstance(self.phone_numbers, Unset):
            phone_numbers = UNSET
        elif isinstance(self.phone_numbers, list):
            phone_numbers = self.phone_numbers

        else:
            phone_numbers = self.phone_numbers

        revenue_usd_lower_bound: None | str | Unset
        if isinstance(self.revenue_usd_lower_bound, Unset):
            revenue_usd_lower_bound = UNSET
        else:
            revenue_usd_lower_bound = self.revenue_usd_lower_bound

        revenue_usd_upper_bound: None | str | Unset
        if isinstance(self.revenue_usd_upper_bound, Unset):
            revenue_usd_upper_bound = UNSET
        else:
            revenue_usd_upper_bound = self.revenue_usd_upper_bound

        company_type: None | str | Unset
        if isinstance(self.company_type, Unset):
            company_type = UNSET
        elif isinstance(self.company_type, PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType1):
            company_type = self.company_type.value
        elif isinstance(
            self.company_type, PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType2Type1
        ):
            company_type = self.company_type.value
        elif isinstance(
            self.company_type, PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType3Type1
        ):
            company_type = self.company_type.value
        else:
            company_type = self.company_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "slug": slug,
            }
        )
        if headline is not UNSET:
            field_dict["headline"] = headline
        if description is not UNSET:
            field_dict["description"] = description
        if employee_count is not UNSET:
            field_dict["employee_count"] = employee_count
        if follower_count is not UNSET:
            field_dict["follower_count"] = follower_count
        if founded_year is not UNSET:
            field_dict["founded_year"] = founded_year
        if industries is not UNSET:
            field_dict["industries"] = industries
        if inferred_location is not UNSET:
            field_dict["inferred_location"] = inferred_location
        if linkedin_url is not UNSET:
            field_dict["linkedin_url"] = linkedin_url
        if locations is not UNSET:
            field_dict["locations"] = locations
        if naics_codes is not UNSET:
            field_dict["naics_codes"] = naics_codes
        if name is not UNSET:
            field_dict["name"] = name
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if specialties is not UNSET:
            field_dict["specialties"] = specialties
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if type_ is not UNSET:
            field_dict["type"] = type_
        if domain is not UNSET:
            field_dict["domain"] = domain
        if website is not UNSET:
            field_dict["website"] = website
        if est_employee_count_lower_bound is not UNSET:
            field_dict["est_employee_count_lower_bound"] = est_employee_count_lower_bound
        if est_employee_count_upper_bound is not UNSET:
            field_dict["est_employee_count_upper_bound"] = est_employee_count_upper_bound
        if standardized_industries is not UNSET:
            field_dict["standardized_industries"] = standardized_industries
        if locations_stats is not UNSET:
            field_dict["locations_stats"] = locations_stats
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if historical_headcount is not UNSET:
            field_dict["historical_headcount"] = historical_headcount
        if hero_image_url is not UNSET:
            field_dict["hero_image_url"] = hero_image_url
        if similar_page_ids is not UNSET:
            field_dict["similar_page_ids"] = similar_page_ids
        if affiliated_page_ids is not UNSET:
            field_dict["affiliated_page_ids"] = affiliated_page_ids
        if showcase_page_ids is not UNSET:
            field_dict["showcase_page_ids"] = showcase_page_ids
        if is_showcase is not UNSET:
            field_dict["is_showcase"] = is_showcase
        if headquarters is not UNSET:
            field_dict["headquarters"] = headquarters
        if button_label is not UNSET:
            field_dict["button_label"] = button_label
        if button_url is not UNSET:
            field_dict["button_url"] = button_url
        if is_auto_generated is not UNSET:
            field_dict["is_auto_generated"] = is_auto_generated
        if is_claimable is not UNSET:
            field_dict["is_claimable"] = is_claimable
        if is_verified is not UNSET:
            field_dict["is_verified"] = is_verified
        if is_messaging_enabled is not UNSET:
            field_dict["is_messaging_enabled"] = is_messaging_enabled
        if jobs_url is not UNSET:
            field_dict["jobs_url"] = jobs_url
        if phone_numbers is not UNSET:
            field_dict["phone_numbers"] = phone_numbers
        if revenue_usd_lower_bound is not UNSET:
            field_dict["revenue_usd_lower_bound"] = revenue_usd_lower_bound
        if revenue_usd_upper_bound is not UNSET:
            field_dict["revenue_usd_upper_bound"] = revenue_usd_upper_bound
        if company_type is not UNSET:
            field_dict["company_type"] = company_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_headquarters_type_0 import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0,  # noqa: PLC0415
        )
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_historical_headcount_type_0 import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0,  # noqa: PLC0415
        )
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_industries_type_0_item import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0IndustriesType0Item,  # noqa: PLC0415
        )
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_inferred_location_type_0 import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0,  # noqa: PLC0415
        )
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_locations_stats_type_0 import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0,  # noqa: PLC0415
        )
        from ..models.poll_batch_live_enrich_response_200_output_results_item_company_type_0_locations_type_0_item import (
            PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsType0Item,  # noqa: PLC0415
        )

        d = dict(src_dict)
        slug = d.pop("slug")

        def _parse_headline(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        headline = _parse_headline(d.pop("headline", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_employee_count(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        employee_count = _parse_employee_count(d.pop("employee_count", UNSET))

        def _parse_follower_count(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        follower_count = _parse_follower_count(d.pop("follower_count", UNSET))

        def _parse_founded_year(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        founded_year = _parse_founded_year(d.pop("founded_year", UNSET))

        def _parse_industries(
            data: object,
        ) -> list[PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0IndustriesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                industries_type_0 = []
                _industries_type_0 = data
                for industries_type_0_item_data in _industries_type_0:
                    industries_type_0_item = (
                        PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0IndustriesType0Item.from_dict(
                            industries_type_0_item_data
                        )
                    )

                    industries_type_0.append(industries_type_0_item)

                return industries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0IndustriesType0Item] | None | Unset,
                data,
            )

        industries = _parse_industries(d.pop("industries", UNSET))

        def _parse_inferred_location(
            data: object,
        ) -> None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inferred_location_type_0 = (
                    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0.from_dict(data)
                )

                return inferred_location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0InferredLocationType0 | Unset, data
            )

        inferred_location = _parse_inferred_location(d.pop("inferred_location", UNSET))

        def _parse_linkedin_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_url = _parse_linkedin_url(d.pop("linkedin_url", UNSET))

        def _parse_locations(
            data: object,
        ) -> list[PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                locations_type_0 = []
                _locations_type_0 = data
                for locations_type_0_item_data in _locations_type_0:
                    locations_type_0_item = (
                        PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsType0Item.from_dict(
                            locations_type_0_item_data
                        )
                    )

                    locations_type_0.append(locations_type_0_item)

                return locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsType0Item] | None | Unset, data
            )

        locations = _parse_locations(d.pop("locations", UNSET))

        def _parse_naics_codes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                naics_codes_type_0 = cast(list[str], data)

                return naics_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        naics_codes = _parse_naics_codes(d.pop("naics_codes", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_org_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        org_id = _parse_org_id(d.pop("org_id", UNSET))

        def _parse_specialties(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                specialties_type_0 = cast(list[str], data)

                return specialties_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        specialties = _parse_specialties(d.pop("specialties", UNSET))

        def _parse_ticker(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticker = _parse_ticker(d.pop("ticker", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain = _parse_domain(d.pop("domain", UNSET))

        def _parse_website(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        website = _parse_website(d.pop("website", UNSET))

        def _parse_est_employee_count_lower_bound(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        est_employee_count_lower_bound = _parse_est_employee_count_lower_bound(
            d.pop("est_employee_count_lower_bound", UNSET)
        )

        def _parse_est_employee_count_upper_bound(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        est_employee_count_upper_bound = _parse_est_employee_count_upper_bound(
            d.pop("est_employee_count_upper_bound", UNSET)
        )

        def _parse_standardized_industries(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                standardized_industries_type_0 = cast(list[str], data)

                return standardized_industries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        standardized_industries = _parse_standardized_industries(d.pop("standardized_industries", UNSET))

        def _parse_locations_stats(
            data: object,
        ) -> None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                locations_stats_type_0 = (
                    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0.from_dict(data)
                )

                return locations_stats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0LocationsStatsType0 | Unset, data
            )

        locations_stats = _parse_locations_stats(d.pop("locations_stats", UNSET))

        def _parse_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_url = _parse_logo_url(d.pop("logo_url", UNSET))

        def _parse_historical_headcount(
            data: object,
        ) -> None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                historical_headcount_type_0 = (
                    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0.from_dict(data)
                )

                return historical_headcount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HistoricalHeadcountType0 | Unset, data
            )

        historical_headcount = _parse_historical_headcount(d.pop("historical_headcount", UNSET))

        def _parse_hero_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hero_image_url = _parse_hero_image_url(d.pop("hero_image_url", UNSET))

        def _parse_similar_page_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                similar_page_ids_type_0 = cast(list[str], data)

                return similar_page_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        similar_page_ids = _parse_similar_page_ids(d.pop("similar_page_ids", UNSET))

        def _parse_affiliated_page_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                affiliated_page_ids_type_0 = cast(list[str], data)

                return affiliated_page_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        affiliated_page_ids = _parse_affiliated_page_ids(d.pop("affiliated_page_ids", UNSET))

        def _parse_showcase_page_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                showcase_page_ids_type_0 = cast(list[str], data)

                return showcase_page_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        showcase_page_ids = _parse_showcase_page_ids(d.pop("showcase_page_ids", UNSET))

        def _parse_is_showcase(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_showcase = _parse_is_showcase(d.pop("is_showcase", UNSET))

        def _parse_headquarters(
            data: object,
        ) -> None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                headquarters_type_0 = (
                    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0.from_dict(data)
                )

                return headquarters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0HeadquartersType0 | Unset, data
            )

        headquarters = _parse_headquarters(d.pop("headquarters", UNSET))

        def _parse_button_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        button_label = _parse_button_label(d.pop("button_label", UNSET))

        def _parse_button_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        button_url = _parse_button_url(d.pop("button_url", UNSET))

        def _parse_is_auto_generated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_auto_generated = _parse_is_auto_generated(d.pop("is_auto_generated", UNSET))

        def _parse_is_claimable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_claimable = _parse_is_claimable(d.pop("is_claimable", UNSET))

        def _parse_is_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_verified = _parse_is_verified(d.pop("is_verified", UNSET))

        def _parse_is_messaging_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_messaging_enabled = _parse_is_messaging_enabled(d.pop("is_messaging_enabled", UNSET))

        def _parse_jobs_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        jobs_url = _parse_jobs_url(d.pop("jobs_url", UNSET))

        def _parse_phone_numbers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                phone_numbers_type_0 = cast(list[str], data)

                return phone_numbers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        phone_numbers = _parse_phone_numbers(d.pop("phone_numbers", UNSET))

        def _parse_revenue_usd_lower_bound(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revenue_usd_lower_bound = _parse_revenue_usd_lower_bound(d.pop("revenue_usd_lower_bound", UNSET))

        def _parse_revenue_usd_upper_bound(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revenue_usd_upper_bound = _parse_revenue_usd_upper_bound(d.pop("revenue_usd_upper_bound", UNSET))

        def _parse_company_type(
            data: object,
        ) -> (
            None
            | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType1
            | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType2Type1
            | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                company_type_type_1 = PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType1(data)

                return company_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                company_type_type_2_type_1 = (
                    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType2Type1(data)
                )

                return company_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                company_type_type_3_type_1 = (
                    PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType3Type1(data)
                )

                return company_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType1
                | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType2Type1
                | PollBatchLiveEnrichResponse200OutputResultsItemCompanyType0CompanyTypeType3Type1
                | Unset,
                data,
            )

        company_type = _parse_company_type(d.pop("company_type", UNSET))

        poll_batch_live_enrich_response_200_output_results_item_company_type_0 = cls(
            slug=slug,
            headline=headline,
            description=description,
            employee_count=employee_count,
            follower_count=follower_count,
            founded_year=founded_year,
            industries=industries,
            inferred_location=inferred_location,
            linkedin_url=linkedin_url,
            locations=locations,
            naics_codes=naics_codes,
            name=name,
            org_id=org_id,
            specialties=specialties,
            ticker=ticker,
            type_=type_,
            domain=domain,
            website=website,
            est_employee_count_lower_bound=est_employee_count_lower_bound,
            est_employee_count_upper_bound=est_employee_count_upper_bound,
            standardized_industries=standardized_industries,
            locations_stats=locations_stats,
            logo_url=logo_url,
            historical_headcount=historical_headcount,
            hero_image_url=hero_image_url,
            similar_page_ids=similar_page_ids,
            affiliated_page_ids=affiliated_page_ids,
            showcase_page_ids=showcase_page_ids,
            is_showcase=is_showcase,
            headquarters=headquarters,
            button_label=button_label,
            button_url=button_url,
            is_auto_generated=is_auto_generated,
            is_claimable=is_claimable,
            is_verified=is_verified,
            is_messaging_enabled=is_messaging_enabled,
            jobs_url=jobs_url,
            phone_numbers=phone_numbers,
            revenue_usd_lower_bound=revenue_usd_lower_bound,
            revenue_usd_upper_bound=revenue_usd_upper_bound,
            company_type=company_type,
        )

        poll_batch_live_enrich_response_200_output_results_item_company_type_0.additional_properties = d
        return poll_batch_live_enrich_response_200_output_results_item_company_type_0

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
