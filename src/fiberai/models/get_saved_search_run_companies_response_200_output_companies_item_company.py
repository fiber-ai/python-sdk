from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_category_type_1 import (
    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType1,
)
from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_category_type_2_type_1 import (
    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType2Type1,
)
from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_category_type_3_type_1 import (
    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType3Type1,
)
from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_company_type_type_1 import (
    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType1,
)
from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_company_type_type_2_type_1 import (
    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType2Type1,
)
from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_company_type_type_3_type_1 import (
    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType3Type1,
)
from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_standard_industries_type_0_item import (
    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStandardIndustriesType0Item,
)
from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_tags_type_0_item import (
    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTagsType0Item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_accelerators_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcceleratorsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_acquired_by_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_acquisitions_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquisitionsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_best_funding_round_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_custom_data_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_employee_count_consensus_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_employee_trends_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeTrendsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_fortune_rankings_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFortuneRankingsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_full_funding_rounds_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFullFundingRoundsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_funding_round_stats_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_funding_rounds_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_headquarters_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_historical_headcount_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_investment_stats_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_investors_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestorsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_industries_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiIndustriesType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_job_posts_stats_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_locations_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiLocationsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_location_consensus_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_locations_stats_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_num_matching_locations_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_parent_company_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_platforms_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_revenue_estimate_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_role_count_matches_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRoleCountMatchesType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_salary_levels_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySalaryLevelsType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_similar_companies_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySimilarCompaniesType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_stock_info_consensus_type_0 import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_technologies_used_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTechnologiesUsedType0Item,
    )
    from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_vesting_schedules_type_0_item import (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyVestingSchedulesType0Item,
    )


T = TypeVar("T", bound="GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompany")


@_attrs_define
class GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompany:
    """
    Attributes:
        linkedin_id (None | str | Unset):
        accelerator_statuses (list[str] | None | Unset):
        accelerators (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcceleratorsType0Item] | None
            | Unset):
        blog_urls (list[str] | None | Unset):
        custom_data (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0 | None | Unset):
        domains (list[str] | None | Unset):
        emails (list[str] | None | Unset):
        phone_numbers (list[str] | None | Unset):
        employee_count_consensus
            (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0 | None | Unset):
        facebook_urls (list[str] | None | Unset):
        fortune_rankings (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFortuneRankingsType0Item]
            | None | Unset):
        vesting_schedules
            (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyVestingSchedulesType0Item] | None | Unset):
        salary_levels (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySalaryLevelsType0Item] | None
            | Unset):
        founded_on_consensus (None | str | Unset):
        github_usernames (list[str] | None | Unset):
        instagram_handles (list[str] | None | Unset):
        latest_funding_consensus (float | None | Unset):
        linkedin_slugs (list[str] | None | Unset):
        linkedin_primary_slug (None | str | Unset):
        li_org_id (None | str | Unset):
        li_category (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType1 |
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType2Type1 |
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType3Type1 | None | Unset):
        li_job_posts_stats (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0 | None |
            Unset):
        li_description (None | str | Unset):
        li_follower_count (float | None | Unset):
        li_headline (None | str | Unset):
        li_industries (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiIndustriesType0Item] | None
            | Unset):
        li_locations (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiLocationsType0Item] | None |
            Unset):
        li_hero_image_url (None | str | Unset):
        li_similar_page_ids (list[str] | None | Unset):
        li_affiliated_page_ids (list[str] | None | Unset):
        li_is_claimable (bool | None | Unset):
        li_is_verified (bool | None | Unset):
        li_is_auto_generated (bool | None | Unset):
        li_button_url (None | str | Unset):
        li_button_label (None | str | Unset):
        li_jobs_url (None | str | Unset):
        li_is_messaging_enabled (bool | None | Unset):
        li_showcase_page_ids (list[str] | None | Unset):
        employee_count_midpoint (float | None | Unset):
        headquarters (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0 | None | Unset):
        li_specialties (list[str] | None | Unset):
        location_consensus (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0 | None
            | Unset):
        locations_stats (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0 | None |
            Unset):
        market_cap_usd (float | None | Unset):
        naics_codes (list[str] | None | Unset):
        names (list[str] | None | Unset):
        preferred_name (None | str | Unset):
        preferred_name_word_count (int | None | Unset):
        revenue_estimate (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0 | None |
            Unset):
        standard_industries
            (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStandardIndustriesType0Item] | None |
            Unset):
        status_consensus (None | str | Unset):
        stock_info_consensus (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0 |
            None | Unset):
        tags (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTagsType0Item] | None | Unset):
        total_funding_consensus (float | None | Unset):
        twitter_handles (list[str] | None | Unset):
        websites (list[str] | None | Unset):
        wellfound_slugs (list[str] | None | Unset):
        youtube_urls (list[str] | None | Unset):
        role_count_matches
            (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRoleCountMatchesType0Item] | None | Unset):
        num_matching_locations (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0
            | None | Unset):
        linkedin_ids (list[str] | None | Unset):
        last_sort_key (None | str | Unset):
        relevance_score (float | None | Unset):
        technology_spend_usd (float | None | Unset):
        historical_headcount (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0 |
            None | Unset):
        cik_numbers (list[str] | None | Unset):
        cage_codes (list[str] | None | Unset):
        duns_numbers (list[str] | None | Unset):
        num_li_locations (float | None | Unset):
        location_name (None | str | Unset):
        crunchbase_slug (None | str | Unset):
        primary_role (None | str | Unset):
        roles (list[str] | None | Unset):
        short_description (None | str | Unset):
        long_description (None | str | Unset):
        is_subsidiary (bool | None | Unset):
        parent (None | str | Unset):
        parent_company (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0 | None |
            Unset):
        acquired_by (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0 | None | Unset):
        num_funding_rounds (float | None | Unset):
        funding_rounds (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundsType0Item] |
            None | Unset):
        num_exits (float | None | Unset):
        investors (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestorsType0Item] | None |
            Unset):
        acquisitions (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquisitionsType0Item] | None
            | Unset):
        best_funding_round (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0 | None
            | Unset):
        funding_stage (None | str | Unset):
        linkedin_url (None | str | Unset):
        li_company_type (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType1 |
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType2Type1 |
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType3Type1 | None | Unset):
        employee_trends (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeTrendsType0Item] |
            None | Unset):
        logo_url (None | str | Unset):
        similar_companies
            (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySimilarCompaniesType0Item] | None | Unset):
        full_funding_rounds
            (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFullFundingRoundsType0Item] | None |
            Unset):
        funding_round_stats (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0 |
            None | Unset):
        investment_stats (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0 | None |
            Unset):
        is_investor (bool | None | Unset):
        investor_type (None | str | Unset):
        investor_categories (list[str] | None | Unset):
        technologies_used
            (list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTechnologiesUsedType0Item] | None | Unset):
        platforms (GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0 | None | Unset):
    """

    linkedin_id: None | str | Unset = UNSET
    accelerator_statuses: list[str] | None | Unset = UNSET
    accelerators: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcceleratorsType0Item] | None | Unset
    ) = UNSET
    blog_urls: list[str] | None | Unset = UNSET
    custom_data: GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0 | None | Unset = UNSET
    domains: list[str] | None | Unset = UNSET
    emails: list[str] | None | Unset = UNSET
    phone_numbers: list[str] | None | Unset = UNSET
    employee_count_consensus: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0 | None | Unset
    ) = UNSET
    facebook_urls: list[str] | None | Unset = UNSET
    fortune_rankings: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFortuneRankingsType0Item] | None | Unset
    ) = UNSET
    vesting_schedules: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyVestingSchedulesType0Item] | None | Unset
    ) = UNSET
    salary_levels: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySalaryLevelsType0Item] | None | Unset
    ) = UNSET
    founded_on_consensus: None | str | Unset = UNSET
    github_usernames: list[str] | None | Unset = UNSET
    instagram_handles: list[str] | None | Unset = UNSET
    latest_funding_consensus: float | None | Unset = UNSET
    linkedin_slugs: list[str] | None | Unset = UNSET
    linkedin_primary_slug: None | str | Unset = UNSET
    li_org_id: None | str | Unset = UNSET
    li_category: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType1
        | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType2Type1
        | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType3Type1
        | None
        | Unset
    ) = UNSET
    li_job_posts_stats: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0 | None | Unset
    ) = UNSET
    li_description: None | str | Unset = UNSET
    li_follower_count: float | None | Unset = UNSET
    li_headline: None | str | Unset = UNSET
    li_industries: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiIndustriesType0Item] | None | Unset
    ) = UNSET
    li_locations: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiLocationsType0Item] | None | Unset
    ) = UNSET
    li_hero_image_url: None | str | Unset = UNSET
    li_similar_page_ids: list[str] | None | Unset = UNSET
    li_affiliated_page_ids: list[str] | None | Unset = UNSET
    li_is_claimable: bool | None | Unset = UNSET
    li_is_verified: bool | None | Unset = UNSET
    li_is_auto_generated: bool | None | Unset = UNSET
    li_button_url: None | str | Unset = UNSET
    li_button_label: None | str | Unset = UNSET
    li_jobs_url: None | str | Unset = UNSET
    li_is_messaging_enabled: bool | None | Unset = UNSET
    li_showcase_page_ids: list[str] | None | Unset = UNSET
    employee_count_midpoint: float | None | Unset = UNSET
    headquarters: GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0 | None | Unset = (
        UNSET
    )
    li_specialties: list[str] | None | Unset = UNSET
    location_consensus: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0 | None | Unset
    ) = UNSET
    locations_stats: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0 | None | Unset
    ) = UNSET
    market_cap_usd: float | None | Unset = UNSET
    naics_codes: list[str] | None | Unset = UNSET
    names: list[str] | None | Unset = UNSET
    preferred_name: None | str | Unset = UNSET
    preferred_name_word_count: int | None | Unset = UNSET
    revenue_estimate: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0 | None | Unset
    ) = UNSET
    standard_industries: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStandardIndustriesType0Item] | None | Unset
    ) = UNSET
    status_consensus: None | str | Unset = UNSET
    stock_info_consensus: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0 | None | Unset
    ) = UNSET
    tags: list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTagsType0Item] | None | Unset = UNSET
    total_funding_consensus: float | None | Unset = UNSET
    twitter_handles: list[str] | None | Unset = UNSET
    websites: list[str] | None | Unset = UNSET
    wellfound_slugs: list[str] | None | Unset = UNSET
    youtube_urls: list[str] | None | Unset = UNSET
    role_count_matches: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRoleCountMatchesType0Item] | None | Unset
    ) = UNSET
    num_matching_locations: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0 | None | Unset
    ) = UNSET
    linkedin_ids: list[str] | None | Unset = UNSET
    last_sort_key: None | str | Unset = UNSET
    relevance_score: float | None | Unset = UNSET
    technology_spend_usd: float | None | Unset = UNSET
    historical_headcount: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0 | None | Unset
    ) = UNSET
    cik_numbers: list[str] | None | Unset = UNSET
    cage_codes: list[str] | None | Unset = UNSET
    duns_numbers: list[str] | None | Unset = UNSET
    num_li_locations: float | None | Unset = UNSET
    location_name: None | str | Unset = UNSET
    crunchbase_slug: None | str | Unset = UNSET
    primary_role: None | str | Unset = UNSET
    roles: list[str] | None | Unset = UNSET
    short_description: None | str | Unset = UNSET
    long_description: None | str | Unset = UNSET
    is_subsidiary: bool | None | Unset = UNSET
    parent: None | str | Unset = UNSET
    parent_company: GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0 | None | Unset = (
        UNSET
    )
    acquired_by: GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0 | None | Unset = UNSET
    num_funding_rounds: float | None | Unset = UNSET
    funding_rounds: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundsType0Item] | None | Unset
    ) = UNSET
    num_exits: float | None | Unset = UNSET
    investors: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestorsType0Item] | None | Unset
    ) = UNSET
    acquisitions: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquisitionsType0Item] | None | Unset
    ) = UNSET
    best_funding_round: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0 | None | Unset
    ) = UNSET
    funding_stage: None | str | Unset = UNSET
    linkedin_url: None | str | Unset = UNSET
    li_company_type: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType1
        | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType2Type1
        | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType3Type1
        | None
        | Unset
    ) = UNSET
    employee_trends: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeTrendsType0Item] | None | Unset
    ) = UNSET
    logo_url: None | str | Unset = UNSET
    similar_companies: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySimilarCompaniesType0Item] | None | Unset
    ) = UNSET
    full_funding_rounds: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFullFundingRoundsType0Item] | None | Unset
    ) = UNSET
    funding_round_stats: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0 | None | Unset
    ) = UNSET
    investment_stats: (
        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0 | None | Unset
    ) = UNSET
    is_investor: bool | None | Unset = UNSET
    investor_type: None | str | Unset = UNSET
    investor_categories: list[str] | None | Unset = UNSET
    technologies_used: (
        list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTechnologiesUsedType0Item] | None | Unset
    ) = UNSET
    platforms: GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_acquired_by_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_best_funding_round_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_custom_data_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_employee_count_consensus_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_funding_round_stats_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_headquarters_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_historical_headcount_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_investment_stats_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_job_posts_stats_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_location_consensus_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_locations_stats_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_num_matching_locations_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_parent_company_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_platforms_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_revenue_estimate_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_stock_info_consensus_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0,  # noqa: PLC0415
        )

        linkedin_id: None | str | Unset
        if isinstance(self.linkedin_id, Unset):
            linkedin_id = UNSET
        else:
            linkedin_id = self.linkedin_id

        accelerator_statuses: list[str] | None | Unset
        if isinstance(self.accelerator_statuses, Unset):
            accelerator_statuses = UNSET
        elif isinstance(self.accelerator_statuses, list):
            accelerator_statuses = self.accelerator_statuses

        else:
            accelerator_statuses = self.accelerator_statuses

        accelerators: list[dict[str, Any]] | None | Unset
        if isinstance(self.accelerators, Unset):
            accelerators = UNSET
        elif isinstance(self.accelerators, list):
            accelerators = []
            for accelerators_type_0_item_data in self.accelerators:
                accelerators_type_0_item = accelerators_type_0_item_data.to_dict()
                accelerators.append(accelerators_type_0_item)

        else:
            accelerators = self.accelerators

        blog_urls: list[str] | None | Unset
        if isinstance(self.blog_urls, Unset):
            blog_urls = UNSET
        elif isinstance(self.blog_urls, list):
            blog_urls = self.blog_urls

        else:
            blog_urls = self.blog_urls

        custom_data: dict[str, Any] | None | Unset
        if isinstance(self.custom_data, Unset):
            custom_data = UNSET
        elif isinstance(
            self.custom_data, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0
        ):
            custom_data = self.custom_data.to_dict()
        else:
            custom_data = self.custom_data

        domains: list[str] | None | Unset
        if isinstance(self.domains, Unset):
            domains = UNSET
        elif isinstance(self.domains, list):
            domains = self.domains

        else:
            domains = self.domains

        emails: list[str] | None | Unset
        if isinstance(self.emails, Unset):
            emails = UNSET
        elif isinstance(self.emails, list):
            emails = self.emails

        else:
            emails = self.emails

        phone_numbers: list[str] | None | Unset
        if isinstance(self.phone_numbers, Unset):
            phone_numbers = UNSET
        elif isinstance(self.phone_numbers, list):
            phone_numbers = self.phone_numbers

        else:
            phone_numbers = self.phone_numbers

        employee_count_consensus: dict[str, Any] | None | Unset
        if isinstance(self.employee_count_consensus, Unset):
            employee_count_consensus = UNSET
        elif isinstance(
            self.employee_count_consensus,
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0,
        ):
            employee_count_consensus = self.employee_count_consensus.to_dict()
        else:
            employee_count_consensus = self.employee_count_consensus

        facebook_urls: list[str] | None | Unset
        if isinstance(self.facebook_urls, Unset):
            facebook_urls = UNSET
        elif isinstance(self.facebook_urls, list):
            facebook_urls = self.facebook_urls

        else:
            facebook_urls = self.facebook_urls

        fortune_rankings: list[dict[str, Any]] | None | Unset
        if isinstance(self.fortune_rankings, Unset):
            fortune_rankings = UNSET
        elif isinstance(self.fortune_rankings, list):
            fortune_rankings = []
            for fortune_rankings_type_0_item_data in self.fortune_rankings:
                fortune_rankings_type_0_item = fortune_rankings_type_0_item_data.to_dict()
                fortune_rankings.append(fortune_rankings_type_0_item)

        else:
            fortune_rankings = self.fortune_rankings

        vesting_schedules: list[dict[str, Any]] | None | Unset
        if isinstance(self.vesting_schedules, Unset):
            vesting_schedules = UNSET
        elif isinstance(self.vesting_schedules, list):
            vesting_schedules = []
            for vesting_schedules_type_0_item_data in self.vesting_schedules:
                vesting_schedules_type_0_item = vesting_schedules_type_0_item_data.to_dict()
                vesting_schedules.append(vesting_schedules_type_0_item)

        else:
            vesting_schedules = self.vesting_schedules

        salary_levels: list[dict[str, Any]] | None | Unset
        if isinstance(self.salary_levels, Unset):
            salary_levels = UNSET
        elif isinstance(self.salary_levels, list):
            salary_levels = []
            for salary_levels_type_0_item_data in self.salary_levels:
                salary_levels_type_0_item = salary_levels_type_0_item_data.to_dict()
                salary_levels.append(salary_levels_type_0_item)

        else:
            salary_levels = self.salary_levels

        founded_on_consensus: None | str | Unset
        if isinstance(self.founded_on_consensus, Unset):
            founded_on_consensus = UNSET
        else:
            founded_on_consensus = self.founded_on_consensus

        github_usernames: list[str] | None | Unset
        if isinstance(self.github_usernames, Unset):
            github_usernames = UNSET
        elif isinstance(self.github_usernames, list):
            github_usernames = self.github_usernames

        else:
            github_usernames = self.github_usernames

        instagram_handles: list[str] | None | Unset
        if isinstance(self.instagram_handles, Unset):
            instagram_handles = UNSET
        elif isinstance(self.instagram_handles, list):
            instagram_handles = self.instagram_handles

        else:
            instagram_handles = self.instagram_handles

        latest_funding_consensus: float | None | Unset
        if isinstance(self.latest_funding_consensus, Unset):
            latest_funding_consensus = UNSET
        else:
            latest_funding_consensus = self.latest_funding_consensus

        linkedin_slugs: list[str] | None | Unset
        if isinstance(self.linkedin_slugs, Unset):
            linkedin_slugs = UNSET
        elif isinstance(self.linkedin_slugs, list):
            linkedin_slugs = self.linkedin_slugs

        else:
            linkedin_slugs = self.linkedin_slugs

        linkedin_primary_slug: None | str | Unset
        if isinstance(self.linkedin_primary_slug, Unset):
            linkedin_primary_slug = UNSET
        else:
            linkedin_primary_slug = self.linkedin_primary_slug

        li_org_id: None | str | Unset
        if isinstance(self.li_org_id, Unset):
            li_org_id = UNSET
        else:
            li_org_id = self.li_org_id

        li_category: None | str | Unset
        if isinstance(self.li_category, Unset):
            li_category = UNSET
        elif isinstance(
            self.li_category, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType1
        ):
            li_category = self.li_category.value
        elif isinstance(
            self.li_category, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType2Type1
        ):
            li_category = self.li_category.value
        elif isinstance(
            self.li_category, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType3Type1
        ):
            li_category = self.li_category.value
        else:
            li_category = self.li_category

        li_job_posts_stats: dict[str, Any] | None | Unset
        if isinstance(self.li_job_posts_stats, Unset):
            li_job_posts_stats = UNSET
        elif isinstance(
            self.li_job_posts_stats, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0
        ):
            li_job_posts_stats = self.li_job_posts_stats.to_dict()
        else:
            li_job_posts_stats = self.li_job_posts_stats

        li_description: None | str | Unset
        if isinstance(self.li_description, Unset):
            li_description = UNSET
        else:
            li_description = self.li_description

        li_follower_count: float | None | Unset
        if isinstance(self.li_follower_count, Unset):
            li_follower_count = UNSET
        else:
            li_follower_count = self.li_follower_count

        li_headline: None | str | Unset
        if isinstance(self.li_headline, Unset):
            li_headline = UNSET
        else:
            li_headline = self.li_headline

        li_industries: list[dict[str, Any]] | None | Unset
        if isinstance(self.li_industries, Unset):
            li_industries = UNSET
        elif isinstance(self.li_industries, list):
            li_industries = []
            for li_industries_type_0_item_data in self.li_industries:
                li_industries_type_0_item = li_industries_type_0_item_data.to_dict()
                li_industries.append(li_industries_type_0_item)

        else:
            li_industries = self.li_industries

        li_locations: list[dict[str, Any]] | None | Unset
        if isinstance(self.li_locations, Unset):
            li_locations = UNSET
        elif isinstance(self.li_locations, list):
            li_locations = []
            for li_locations_type_0_item_data in self.li_locations:
                li_locations_type_0_item = li_locations_type_0_item_data.to_dict()
                li_locations.append(li_locations_type_0_item)

        else:
            li_locations = self.li_locations

        li_hero_image_url: None | str | Unset
        if isinstance(self.li_hero_image_url, Unset):
            li_hero_image_url = UNSET
        else:
            li_hero_image_url = self.li_hero_image_url

        li_similar_page_ids: list[str] | None | Unset
        if isinstance(self.li_similar_page_ids, Unset):
            li_similar_page_ids = UNSET
        elif isinstance(self.li_similar_page_ids, list):
            li_similar_page_ids = self.li_similar_page_ids

        else:
            li_similar_page_ids = self.li_similar_page_ids

        li_affiliated_page_ids: list[str] | None | Unset
        if isinstance(self.li_affiliated_page_ids, Unset):
            li_affiliated_page_ids = UNSET
        elif isinstance(self.li_affiliated_page_ids, list):
            li_affiliated_page_ids = self.li_affiliated_page_ids

        else:
            li_affiliated_page_ids = self.li_affiliated_page_ids

        li_is_claimable: bool | None | Unset
        if isinstance(self.li_is_claimable, Unset):
            li_is_claimable = UNSET
        else:
            li_is_claimable = self.li_is_claimable

        li_is_verified: bool | None | Unset
        if isinstance(self.li_is_verified, Unset):
            li_is_verified = UNSET
        else:
            li_is_verified = self.li_is_verified

        li_is_auto_generated: bool | None | Unset
        if isinstance(self.li_is_auto_generated, Unset):
            li_is_auto_generated = UNSET
        else:
            li_is_auto_generated = self.li_is_auto_generated

        li_button_url: None | str | Unset
        if isinstance(self.li_button_url, Unset):
            li_button_url = UNSET
        else:
            li_button_url = self.li_button_url

        li_button_label: None | str | Unset
        if isinstance(self.li_button_label, Unset):
            li_button_label = UNSET
        else:
            li_button_label = self.li_button_label

        li_jobs_url: None | str | Unset
        if isinstance(self.li_jobs_url, Unset):
            li_jobs_url = UNSET
        else:
            li_jobs_url = self.li_jobs_url

        li_is_messaging_enabled: bool | None | Unset
        if isinstance(self.li_is_messaging_enabled, Unset):
            li_is_messaging_enabled = UNSET
        else:
            li_is_messaging_enabled = self.li_is_messaging_enabled

        li_showcase_page_ids: list[str] | None | Unset
        if isinstance(self.li_showcase_page_ids, Unset):
            li_showcase_page_ids = UNSET
        elif isinstance(self.li_showcase_page_ids, list):
            li_showcase_page_ids = self.li_showcase_page_ids

        else:
            li_showcase_page_ids = self.li_showcase_page_ids

        employee_count_midpoint: float | None | Unset
        if isinstance(self.employee_count_midpoint, Unset):
            employee_count_midpoint = UNSET
        else:
            employee_count_midpoint = self.employee_count_midpoint

        headquarters: dict[str, Any] | None | Unset
        if isinstance(self.headquarters, Unset):
            headquarters = UNSET
        elif isinstance(
            self.headquarters, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0
        ):
            headquarters = self.headquarters.to_dict()
        else:
            headquarters = self.headquarters

        li_specialties: list[str] | None | Unset
        if isinstance(self.li_specialties, Unset):
            li_specialties = UNSET
        elif isinstance(self.li_specialties, list):
            li_specialties = self.li_specialties

        else:
            li_specialties = self.li_specialties

        location_consensus: dict[str, Any] | None | Unset
        if isinstance(self.location_consensus, Unset):
            location_consensus = UNSET
        elif isinstance(
            self.location_consensus,
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0,
        ):
            location_consensus = self.location_consensus.to_dict()
        else:
            location_consensus = self.location_consensus

        locations_stats: dict[str, Any] | None | Unset
        if isinstance(self.locations_stats, Unset):
            locations_stats = UNSET
        elif isinstance(
            self.locations_stats, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0
        ):
            locations_stats = self.locations_stats.to_dict()
        else:
            locations_stats = self.locations_stats

        market_cap_usd: float | None | Unset
        if isinstance(self.market_cap_usd, Unset):
            market_cap_usd = UNSET
        else:
            market_cap_usd = self.market_cap_usd

        naics_codes: list[str] | None | Unset
        if isinstance(self.naics_codes, Unset):
            naics_codes = UNSET
        elif isinstance(self.naics_codes, list):
            naics_codes = self.naics_codes

        else:
            naics_codes = self.naics_codes

        names: list[str] | None | Unset
        if isinstance(self.names, Unset):
            names = UNSET
        elif isinstance(self.names, list):
            names = self.names

        else:
            names = self.names

        preferred_name: None | str | Unset
        if isinstance(self.preferred_name, Unset):
            preferred_name = UNSET
        else:
            preferred_name = self.preferred_name

        preferred_name_word_count: int | None | Unset
        if isinstance(self.preferred_name_word_count, Unset):
            preferred_name_word_count = UNSET
        else:
            preferred_name_word_count = self.preferred_name_word_count

        revenue_estimate: dict[str, Any] | None | Unset
        if isinstance(self.revenue_estimate, Unset):
            revenue_estimate = UNSET
        elif isinstance(
            self.revenue_estimate, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0
        ):
            revenue_estimate = self.revenue_estimate.to_dict()
        else:
            revenue_estimate = self.revenue_estimate

        standard_industries: list[str] | None | Unset
        if isinstance(self.standard_industries, Unset):
            standard_industries = UNSET
        elif isinstance(self.standard_industries, list):
            standard_industries = []
            for standard_industries_type_0_item_data in self.standard_industries:
                standard_industries_type_0_item = standard_industries_type_0_item_data.value
                standard_industries.append(standard_industries_type_0_item)

        else:
            standard_industries = self.standard_industries

        status_consensus: None | str | Unset
        if isinstance(self.status_consensus, Unset):
            status_consensus = UNSET
        else:
            status_consensus = self.status_consensus

        stock_info_consensus: dict[str, Any] | None | Unset
        if isinstance(self.stock_info_consensus, Unset):
            stock_info_consensus = UNSET
        elif isinstance(
            self.stock_info_consensus,
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0,
        ):
            stock_info_consensus = self.stock_info_consensus.to_dict()
        else:
            stock_info_consensus = self.stock_info_consensus

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item = tags_type_0_item_data.value
                tags.append(tags_type_0_item)

        else:
            tags = self.tags

        total_funding_consensus: float | None | Unset
        if isinstance(self.total_funding_consensus, Unset):
            total_funding_consensus = UNSET
        else:
            total_funding_consensus = self.total_funding_consensus

        twitter_handles: list[str] | None | Unset
        if isinstance(self.twitter_handles, Unset):
            twitter_handles = UNSET
        elif isinstance(self.twitter_handles, list):
            twitter_handles = self.twitter_handles

        else:
            twitter_handles = self.twitter_handles

        websites: list[str] | None | Unset
        if isinstance(self.websites, Unset):
            websites = UNSET
        elif isinstance(self.websites, list):
            websites = self.websites

        else:
            websites = self.websites

        wellfound_slugs: list[str] | None | Unset
        if isinstance(self.wellfound_slugs, Unset):
            wellfound_slugs = UNSET
        elif isinstance(self.wellfound_slugs, list):
            wellfound_slugs = self.wellfound_slugs

        else:
            wellfound_slugs = self.wellfound_slugs

        youtube_urls: list[str] | None | Unset
        if isinstance(self.youtube_urls, Unset):
            youtube_urls = UNSET
        elif isinstance(self.youtube_urls, list):
            youtube_urls = self.youtube_urls

        else:
            youtube_urls = self.youtube_urls

        role_count_matches: list[dict[str, Any]] | None | Unset
        if isinstance(self.role_count_matches, Unset):
            role_count_matches = UNSET
        elif isinstance(self.role_count_matches, list):
            role_count_matches = []
            for role_count_matches_type_0_item_data in self.role_count_matches:
                role_count_matches_type_0_item = role_count_matches_type_0_item_data.to_dict()
                role_count_matches.append(role_count_matches_type_0_item)

        else:
            role_count_matches = self.role_count_matches

        num_matching_locations: dict[str, Any] | None | Unset
        if isinstance(self.num_matching_locations, Unset):
            num_matching_locations = UNSET
        elif isinstance(
            self.num_matching_locations,
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0,
        ):
            num_matching_locations = self.num_matching_locations.to_dict()
        else:
            num_matching_locations = self.num_matching_locations

        linkedin_ids: list[str] | None | Unset
        if isinstance(self.linkedin_ids, Unset):
            linkedin_ids = UNSET
        elif isinstance(self.linkedin_ids, list):
            linkedin_ids = self.linkedin_ids

        else:
            linkedin_ids = self.linkedin_ids

        last_sort_key: None | str | Unset
        if isinstance(self.last_sort_key, Unset):
            last_sort_key = UNSET
        else:
            last_sort_key = self.last_sort_key

        relevance_score: float | None | Unset
        if isinstance(self.relevance_score, Unset):
            relevance_score = UNSET
        else:
            relevance_score = self.relevance_score

        technology_spend_usd: float | None | Unset
        if isinstance(self.technology_spend_usd, Unset):
            technology_spend_usd = UNSET
        else:
            technology_spend_usd = self.technology_spend_usd

        historical_headcount: dict[str, Any] | None | Unset
        if isinstance(self.historical_headcount, Unset):
            historical_headcount = UNSET
        elif isinstance(
            self.historical_headcount,
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0,
        ):
            historical_headcount = self.historical_headcount.to_dict()
        else:
            historical_headcount = self.historical_headcount

        cik_numbers: list[str] | None | Unset
        if isinstance(self.cik_numbers, Unset):
            cik_numbers = UNSET
        elif isinstance(self.cik_numbers, list):
            cik_numbers = self.cik_numbers

        else:
            cik_numbers = self.cik_numbers

        cage_codes: list[str] | None | Unset
        if isinstance(self.cage_codes, Unset):
            cage_codes = UNSET
        elif isinstance(self.cage_codes, list):
            cage_codes = self.cage_codes

        else:
            cage_codes = self.cage_codes

        duns_numbers: list[str] | None | Unset
        if isinstance(self.duns_numbers, Unset):
            duns_numbers = UNSET
        elif isinstance(self.duns_numbers, list):
            duns_numbers = self.duns_numbers

        else:
            duns_numbers = self.duns_numbers

        num_li_locations: float | None | Unset
        if isinstance(self.num_li_locations, Unset):
            num_li_locations = UNSET
        else:
            num_li_locations = self.num_li_locations

        location_name: None | str | Unset
        if isinstance(self.location_name, Unset):
            location_name = UNSET
        else:
            location_name = self.location_name

        crunchbase_slug: None | str | Unset
        if isinstance(self.crunchbase_slug, Unset):
            crunchbase_slug = UNSET
        else:
            crunchbase_slug = self.crunchbase_slug

        primary_role: None | str | Unset
        if isinstance(self.primary_role, Unset):
            primary_role = UNSET
        else:
            primary_role = self.primary_role

        roles: list[str] | None | Unset
        if isinstance(self.roles, Unset):
            roles = UNSET
        elif isinstance(self.roles, list):
            roles = self.roles

        else:
            roles = self.roles

        short_description: None | str | Unset
        if isinstance(self.short_description, Unset):
            short_description = UNSET
        else:
            short_description = self.short_description

        long_description: None | str | Unset
        if isinstance(self.long_description, Unset):
            long_description = UNSET
        else:
            long_description = self.long_description

        is_subsidiary: bool | None | Unset
        if isinstance(self.is_subsidiary, Unset):
            is_subsidiary = UNSET
        else:
            is_subsidiary = self.is_subsidiary

        parent: None | str | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        else:
            parent = self.parent

        parent_company: dict[str, Any] | None | Unset
        if isinstance(self.parent_company, Unset):
            parent_company = UNSET
        elif isinstance(
            self.parent_company, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0
        ):
            parent_company = self.parent_company.to_dict()
        else:
            parent_company = self.parent_company

        acquired_by: dict[str, Any] | None | Unset
        if isinstance(self.acquired_by, Unset):
            acquired_by = UNSET
        elif isinstance(
            self.acquired_by, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0
        ):
            acquired_by = self.acquired_by.to_dict()
        else:
            acquired_by = self.acquired_by

        num_funding_rounds: float | None | Unset
        if isinstance(self.num_funding_rounds, Unset):
            num_funding_rounds = UNSET
        else:
            num_funding_rounds = self.num_funding_rounds

        funding_rounds: list[dict[str, Any]] | None | Unset
        if isinstance(self.funding_rounds, Unset):
            funding_rounds = UNSET
        elif isinstance(self.funding_rounds, list):
            funding_rounds = []
            for funding_rounds_type_0_item_data in self.funding_rounds:
                funding_rounds_type_0_item = funding_rounds_type_0_item_data.to_dict()
                funding_rounds.append(funding_rounds_type_0_item)

        else:
            funding_rounds = self.funding_rounds

        num_exits: float | None | Unset
        if isinstance(self.num_exits, Unset):
            num_exits = UNSET
        else:
            num_exits = self.num_exits

        investors: list[dict[str, Any]] | None | Unset
        if isinstance(self.investors, Unset):
            investors = UNSET
        elif isinstance(self.investors, list):
            investors = []
            for investors_type_0_item_data in self.investors:
                investors_type_0_item = investors_type_0_item_data.to_dict()
                investors.append(investors_type_0_item)

        else:
            investors = self.investors

        acquisitions: list[dict[str, Any]] | None | Unset
        if isinstance(self.acquisitions, Unset):
            acquisitions = UNSET
        elif isinstance(self.acquisitions, list):
            acquisitions = []
            for acquisitions_type_0_item_data in self.acquisitions:
                acquisitions_type_0_item = acquisitions_type_0_item_data.to_dict()
                acquisitions.append(acquisitions_type_0_item)

        else:
            acquisitions = self.acquisitions

        best_funding_round: dict[str, Any] | None | Unset
        if isinstance(self.best_funding_round, Unset):
            best_funding_round = UNSET
        elif isinstance(
            self.best_funding_round,
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0,
        ):
            best_funding_round = self.best_funding_round.to_dict()
        else:
            best_funding_round = self.best_funding_round

        funding_stage: None | str | Unset
        if isinstance(self.funding_stage, Unset):
            funding_stage = UNSET
        else:
            funding_stage = self.funding_stage

        linkedin_url: None | str | Unset
        if isinstance(self.linkedin_url, Unset):
            linkedin_url = UNSET
        else:
            linkedin_url = self.linkedin_url

        li_company_type: None | str | Unset
        if isinstance(self.li_company_type, Unset):
            li_company_type = UNSET
        elif isinstance(
            self.li_company_type, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType1
        ):
            li_company_type = self.li_company_type.value
        elif isinstance(
            self.li_company_type, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType2Type1
        ):
            li_company_type = self.li_company_type.value
        elif isinstance(
            self.li_company_type, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType3Type1
        ):
            li_company_type = self.li_company_type.value
        else:
            li_company_type = self.li_company_type

        employee_trends: list[dict[str, Any]] | None | Unset
        if isinstance(self.employee_trends, Unset):
            employee_trends = UNSET
        elif isinstance(self.employee_trends, list):
            employee_trends = []
            for employee_trends_type_0_item_data in self.employee_trends:
                employee_trends_type_0_item = employee_trends_type_0_item_data.to_dict()
                employee_trends.append(employee_trends_type_0_item)

        else:
            employee_trends = self.employee_trends

        logo_url: None | str | Unset
        if isinstance(self.logo_url, Unset):
            logo_url = UNSET
        else:
            logo_url = self.logo_url

        similar_companies: list[dict[str, Any]] | None | Unset
        if isinstance(self.similar_companies, Unset):
            similar_companies = UNSET
        elif isinstance(self.similar_companies, list):
            similar_companies = []
            for similar_companies_type_0_item_data in self.similar_companies:
                similar_companies_type_0_item = similar_companies_type_0_item_data.to_dict()
                similar_companies.append(similar_companies_type_0_item)

        else:
            similar_companies = self.similar_companies

        full_funding_rounds: list[dict[str, Any]] | None | Unset
        if isinstance(self.full_funding_rounds, Unset):
            full_funding_rounds = UNSET
        elif isinstance(self.full_funding_rounds, list):
            full_funding_rounds = []
            for full_funding_rounds_type_0_item_data in self.full_funding_rounds:
                full_funding_rounds_type_0_item = full_funding_rounds_type_0_item_data.to_dict()
                full_funding_rounds.append(full_funding_rounds_type_0_item)

        else:
            full_funding_rounds = self.full_funding_rounds

        funding_round_stats: dict[str, Any] | None | Unset
        if isinstance(self.funding_round_stats, Unset):
            funding_round_stats = UNSET
        elif isinstance(
            self.funding_round_stats,
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0,
        ):
            funding_round_stats = self.funding_round_stats.to_dict()
        else:
            funding_round_stats = self.funding_round_stats

        investment_stats: dict[str, Any] | None | Unset
        if isinstance(self.investment_stats, Unset):
            investment_stats = UNSET
        elif isinstance(
            self.investment_stats, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0
        ):
            investment_stats = self.investment_stats.to_dict()
        else:
            investment_stats = self.investment_stats

        is_investor: bool | None | Unset
        if isinstance(self.is_investor, Unset):
            is_investor = UNSET
        else:
            is_investor = self.is_investor

        investor_type: None | str | Unset
        if isinstance(self.investor_type, Unset):
            investor_type = UNSET
        else:
            investor_type = self.investor_type

        investor_categories: list[str] | None | Unset
        if isinstance(self.investor_categories, Unset):
            investor_categories = UNSET
        elif isinstance(self.investor_categories, list):
            investor_categories = self.investor_categories

        else:
            investor_categories = self.investor_categories

        technologies_used: list[dict[str, Any]] | None | Unset
        if isinstance(self.technologies_used, Unset):
            technologies_used = UNSET
        elif isinstance(self.technologies_used, list):
            technologies_used = []
            for technologies_used_type_0_item_data in self.technologies_used:
                technologies_used_type_0_item = technologies_used_type_0_item_data.to_dict()
                technologies_used.append(technologies_used_type_0_item)

        else:
            technologies_used = self.technologies_used

        platforms: dict[str, Any] | None | Unset
        if isinstance(self.platforms, Unset):
            platforms = UNSET
        elif isinstance(self.platforms, GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0):
            platforms = self.platforms.to_dict()
        else:
            platforms = self.platforms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if linkedin_id is not UNSET:
            field_dict["linkedin_id"] = linkedin_id
        if accelerator_statuses is not UNSET:
            field_dict["accelerator_statuses"] = accelerator_statuses
        if accelerators is not UNSET:
            field_dict["accelerators"] = accelerators
        if blog_urls is not UNSET:
            field_dict["blog_urls"] = blog_urls
        if custom_data is not UNSET:
            field_dict["custom_data"] = custom_data
        if domains is not UNSET:
            field_dict["domains"] = domains
        if emails is not UNSET:
            field_dict["emails"] = emails
        if phone_numbers is not UNSET:
            field_dict["phone_numbers"] = phone_numbers
        if employee_count_consensus is not UNSET:
            field_dict["employee_count_consensus"] = employee_count_consensus
        if facebook_urls is not UNSET:
            field_dict["facebook_urls"] = facebook_urls
        if fortune_rankings is not UNSET:
            field_dict["fortune_rankings"] = fortune_rankings
        if vesting_schedules is not UNSET:
            field_dict["vesting_schedules"] = vesting_schedules
        if salary_levels is not UNSET:
            field_dict["salary_levels"] = salary_levels
        if founded_on_consensus is not UNSET:
            field_dict["founded_on_consensus"] = founded_on_consensus
        if github_usernames is not UNSET:
            field_dict["github_usernames"] = github_usernames
        if instagram_handles is not UNSET:
            field_dict["instagram_handles"] = instagram_handles
        if latest_funding_consensus is not UNSET:
            field_dict["latest_funding_consensus"] = latest_funding_consensus
        if linkedin_slugs is not UNSET:
            field_dict["linkedin_slugs"] = linkedin_slugs
        if linkedin_primary_slug is not UNSET:
            field_dict["linkedin_primary_slug"] = linkedin_primary_slug
        if li_org_id is not UNSET:
            field_dict["li_org_id"] = li_org_id
        if li_category is not UNSET:
            field_dict["li_category"] = li_category
        if li_job_posts_stats is not UNSET:
            field_dict["li_job_posts_stats"] = li_job_posts_stats
        if li_description is not UNSET:
            field_dict["li_description"] = li_description
        if li_follower_count is not UNSET:
            field_dict["li_follower_count"] = li_follower_count
        if li_headline is not UNSET:
            field_dict["li_headline"] = li_headline
        if li_industries is not UNSET:
            field_dict["li_industries"] = li_industries
        if li_locations is not UNSET:
            field_dict["li_locations"] = li_locations
        if li_hero_image_url is not UNSET:
            field_dict["li_hero_image_url"] = li_hero_image_url
        if li_similar_page_ids is not UNSET:
            field_dict["li_similar_page_ids"] = li_similar_page_ids
        if li_affiliated_page_ids is not UNSET:
            field_dict["li_affiliated_page_ids"] = li_affiliated_page_ids
        if li_is_claimable is not UNSET:
            field_dict["li_is_claimable"] = li_is_claimable
        if li_is_verified is not UNSET:
            field_dict["li_is_verified"] = li_is_verified
        if li_is_auto_generated is not UNSET:
            field_dict["li_is_auto_generated"] = li_is_auto_generated
        if li_button_url is not UNSET:
            field_dict["li_button_url"] = li_button_url
        if li_button_label is not UNSET:
            field_dict["li_button_label"] = li_button_label
        if li_jobs_url is not UNSET:
            field_dict["li_jobs_url"] = li_jobs_url
        if li_is_messaging_enabled is not UNSET:
            field_dict["li_is_messaging_enabled"] = li_is_messaging_enabled
        if li_showcase_page_ids is not UNSET:
            field_dict["li_showcase_page_ids"] = li_showcase_page_ids
        if employee_count_midpoint is not UNSET:
            field_dict["employee_count_midpoint"] = employee_count_midpoint
        if headquarters is not UNSET:
            field_dict["headquarters"] = headquarters
        if li_specialties is not UNSET:
            field_dict["li_specialties"] = li_specialties
        if location_consensus is not UNSET:
            field_dict["location_consensus"] = location_consensus
        if locations_stats is not UNSET:
            field_dict["locations_stats"] = locations_stats
        if market_cap_usd is not UNSET:
            field_dict["market_cap_usd"] = market_cap_usd
        if naics_codes is not UNSET:
            field_dict["naics_codes"] = naics_codes
        if names is not UNSET:
            field_dict["names"] = names
        if preferred_name is not UNSET:
            field_dict["preferred_name"] = preferred_name
        if preferred_name_word_count is not UNSET:
            field_dict["preferred_name_word_count"] = preferred_name_word_count
        if revenue_estimate is not UNSET:
            field_dict["revenue_estimate"] = revenue_estimate
        if standard_industries is not UNSET:
            field_dict["standard_industries"] = standard_industries
        if status_consensus is not UNSET:
            field_dict["status_consensus"] = status_consensus
        if stock_info_consensus is not UNSET:
            field_dict["stock_info_consensus"] = stock_info_consensus
        if tags is not UNSET:
            field_dict["tags"] = tags
        if total_funding_consensus is not UNSET:
            field_dict["total_funding_consensus"] = total_funding_consensus
        if twitter_handles is not UNSET:
            field_dict["twitter_handles"] = twitter_handles
        if websites is not UNSET:
            field_dict["websites"] = websites
        if wellfound_slugs is not UNSET:
            field_dict["wellfound_slugs"] = wellfound_slugs
        if youtube_urls is not UNSET:
            field_dict["youtube_urls"] = youtube_urls
        if role_count_matches is not UNSET:
            field_dict["role_count_matches"] = role_count_matches
        if num_matching_locations is not UNSET:
            field_dict["num_matching_locations"] = num_matching_locations
        if linkedin_ids is not UNSET:
            field_dict["linkedin_ids"] = linkedin_ids
        if last_sort_key is not UNSET:
            field_dict["last_sort_key"] = last_sort_key
        if relevance_score is not UNSET:
            field_dict["relevance_score"] = relevance_score
        if technology_spend_usd is not UNSET:
            field_dict["technology_spend_usd"] = technology_spend_usd
        if historical_headcount is not UNSET:
            field_dict["historical_headcount"] = historical_headcount
        if cik_numbers is not UNSET:
            field_dict["cik_numbers"] = cik_numbers
        if cage_codes is not UNSET:
            field_dict["cage_codes"] = cage_codes
        if duns_numbers is not UNSET:
            field_dict["duns_numbers"] = duns_numbers
        if num_li_locations is not UNSET:
            field_dict["num_li_locations"] = num_li_locations
        if location_name is not UNSET:
            field_dict["location_name"] = location_name
        if crunchbase_slug is not UNSET:
            field_dict["crunchbase_slug"] = crunchbase_slug
        if primary_role is not UNSET:
            field_dict["primary_role"] = primary_role
        if roles is not UNSET:
            field_dict["roles"] = roles
        if short_description is not UNSET:
            field_dict["short_description"] = short_description
        if long_description is not UNSET:
            field_dict["long_description"] = long_description
        if is_subsidiary is not UNSET:
            field_dict["is_subsidiary"] = is_subsidiary
        if parent is not UNSET:
            field_dict["parent"] = parent
        if parent_company is not UNSET:
            field_dict["parent_company"] = parent_company
        if acquired_by is not UNSET:
            field_dict["acquired_by"] = acquired_by
        if num_funding_rounds is not UNSET:
            field_dict["num_funding_rounds"] = num_funding_rounds
        if funding_rounds is not UNSET:
            field_dict["funding_rounds"] = funding_rounds
        if num_exits is not UNSET:
            field_dict["num_exits"] = num_exits
        if investors is not UNSET:
            field_dict["investors"] = investors
        if acquisitions is not UNSET:
            field_dict["acquisitions"] = acquisitions
        if best_funding_round is not UNSET:
            field_dict["best_funding_round"] = best_funding_round
        if funding_stage is not UNSET:
            field_dict["funding_stage"] = funding_stage
        if linkedin_url is not UNSET:
            field_dict["linkedin_url"] = linkedin_url
        if li_company_type is not UNSET:
            field_dict["li_company_type"] = li_company_type
        if employee_trends is not UNSET:
            field_dict["employee_trends"] = employee_trends
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if similar_companies is not UNSET:
            field_dict["similar_companies"] = similar_companies
        if full_funding_rounds is not UNSET:
            field_dict["full_funding_rounds"] = full_funding_rounds
        if funding_round_stats is not UNSET:
            field_dict["funding_round_stats"] = funding_round_stats
        if investment_stats is not UNSET:
            field_dict["investment_stats"] = investment_stats
        if is_investor is not UNSET:
            field_dict["is_investor"] = is_investor
        if investor_type is not UNSET:
            field_dict["investor_type"] = investor_type
        if investor_categories is not UNSET:
            field_dict["investor_categories"] = investor_categories
        if technologies_used is not UNSET:
            field_dict["technologies_used"] = technologies_used
        if platforms is not UNSET:
            field_dict["platforms"] = platforms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_accelerators_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcceleratorsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_acquired_by_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_acquisitions_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquisitionsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_best_funding_round_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_custom_data_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_employee_count_consensus_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_employee_trends_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeTrendsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_fortune_rankings_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFortuneRankingsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_full_funding_rounds_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFullFundingRoundsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_funding_round_stats_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_funding_rounds_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_headquarters_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_historical_headcount_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_investment_stats_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_investors_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestorsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_industries_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiIndustriesType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_job_posts_stats_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_li_locations_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiLocationsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_location_consensus_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_locations_stats_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_num_matching_locations_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_parent_company_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_platforms_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_revenue_estimate_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_role_count_matches_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRoleCountMatchesType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_salary_levels_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySalaryLevelsType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_similar_companies_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySimilarCompaniesType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_stock_info_consensus_type_0 import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_technologies_used_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTechnologiesUsedType0Item,  # noqa: PLC0415
        )
        from ..models.get_saved_search_run_companies_response_200_output_companies_item_company_vesting_schedules_type_0_item import (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyVestingSchedulesType0Item,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_linkedin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_id = _parse_linkedin_id(d.pop("linkedin_id", UNSET))

        def _parse_accelerator_statuses(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                accelerator_statuses_type_0 = cast(list[str], data)

                return accelerator_statuses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        accelerator_statuses = _parse_accelerator_statuses(d.pop("accelerator_statuses", UNSET))

        def _parse_accelerators(
            data: object,
        ) -> list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcceleratorsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                accelerators_type_0 = []
                _accelerators_type_0 = data
                for accelerators_type_0_item_data in _accelerators_type_0:
                    accelerators_type_0_item = (
                        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcceleratorsType0Item.from_dict(
                            accelerators_type_0_item_data
                        )
                    )

                    accelerators_type_0.append(accelerators_type_0_item)

                return accelerators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcceleratorsType0Item]
                | None
                | Unset,
                data,
            )

        accelerators = _parse_accelerators(d.pop("accelerators", UNSET))

        def _parse_blog_urls(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                blog_urls_type_0 = cast(list[str], data)

                return blog_urls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        blog_urls = _parse_blog_urls(d.pop("blog_urls", UNSET))

        def _parse_custom_data(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_data_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0.from_dict(data)
                )

                return custom_data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyCustomDataType0 | None | Unset, data
            )

        custom_data = _parse_custom_data(d.pop("custom_data", UNSET))

        def _parse_domains(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                domains_type_0 = cast(list[str], data)

                return domains_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        domains = _parse_domains(d.pop("domains", UNSET))

        def _parse_emails(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                emails_type_0 = cast(list[str], data)

                return emails_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        emails = _parse_emails(d.pop("emails", UNSET))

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

        def _parse_employee_count_consensus(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                employee_count_consensus_type_0 = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0.from_dict(
                    data
                )

                return employee_count_consensus_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeCountConsensusType0
                | None
                | Unset,
                data,
            )

        employee_count_consensus = _parse_employee_count_consensus(d.pop("employee_count_consensus", UNSET))

        def _parse_facebook_urls(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                facebook_urls_type_0 = cast(list[str], data)

                return facebook_urls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        facebook_urls = _parse_facebook_urls(d.pop("facebook_urls", UNSET))

        def _parse_fortune_rankings(
            data: object,
        ) -> (
            list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFortuneRankingsType0Item] | None | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fortune_rankings_type_0 = []
                _fortune_rankings_type_0 = data
                for fortune_rankings_type_0_item_data in _fortune_rankings_type_0:
                    fortune_rankings_type_0_item = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFortuneRankingsType0Item.from_dict(
                        fortune_rankings_type_0_item_data
                    )

                    fortune_rankings_type_0.append(fortune_rankings_type_0_item)

                return fortune_rankings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFortuneRankingsType0Item]
                | None
                | Unset,
                data,
            )

        fortune_rankings = _parse_fortune_rankings(d.pop("fortune_rankings", UNSET))

        def _parse_vesting_schedules(
            data: object,
        ) -> (
            list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyVestingSchedulesType0Item]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                vesting_schedules_type_0 = []
                _vesting_schedules_type_0 = data
                for vesting_schedules_type_0_item_data in _vesting_schedules_type_0:
                    vesting_schedules_type_0_item = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyVestingSchedulesType0Item.from_dict(
                        vesting_schedules_type_0_item_data
                    )

                    vesting_schedules_type_0.append(vesting_schedules_type_0_item)

                return vesting_schedules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyVestingSchedulesType0Item]
                | None
                | Unset,
                data,
            )

        vesting_schedules = _parse_vesting_schedules(d.pop("vesting_schedules", UNSET))

        def _parse_salary_levels(
            data: object,
        ) -> list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySalaryLevelsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                salary_levels_type_0 = []
                _salary_levels_type_0 = data
                for salary_levels_type_0_item_data in _salary_levels_type_0:
                    salary_levels_type_0_item = (
                        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySalaryLevelsType0Item.from_dict(
                            salary_levels_type_0_item_data
                        )
                    )

                    salary_levels_type_0.append(salary_levels_type_0_item)

                return salary_levels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySalaryLevelsType0Item]
                | None
                | Unset,
                data,
            )

        salary_levels = _parse_salary_levels(d.pop("salary_levels", UNSET))

        def _parse_founded_on_consensus(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        founded_on_consensus = _parse_founded_on_consensus(d.pop("founded_on_consensus", UNSET))

        def _parse_github_usernames(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                github_usernames_type_0 = cast(list[str], data)

                return github_usernames_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        github_usernames = _parse_github_usernames(d.pop("github_usernames", UNSET))

        def _parse_instagram_handles(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                instagram_handles_type_0 = cast(list[str], data)

                return instagram_handles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        instagram_handles = _parse_instagram_handles(d.pop("instagram_handles", UNSET))

        def _parse_latest_funding_consensus(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        latest_funding_consensus = _parse_latest_funding_consensus(d.pop("latest_funding_consensus", UNSET))

        def _parse_linkedin_slugs(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                linkedin_slugs_type_0 = cast(list[str], data)

                return linkedin_slugs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        linkedin_slugs = _parse_linkedin_slugs(d.pop("linkedin_slugs", UNSET))

        def _parse_linkedin_primary_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_primary_slug = _parse_linkedin_primary_slug(d.pop("linkedin_primary_slug", UNSET))

        def _parse_li_org_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        li_org_id = _parse_li_org_id(d.pop("li_org_id", UNSET))

        def _parse_li_category(
            data: object,
        ) -> (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType1
            | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType2Type1
            | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType3Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                li_category_type_1 = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType1(
                    data
                )

                return li_category_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                li_category_type_2_type_1 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType2Type1(data)
                )

                return li_category_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                li_category_type_3_type_1 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType3Type1(data)
                )

                return li_category_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType1
                | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType2Type1
                | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCategoryType3Type1
                | None
                | Unset,
                data,
            )

        li_category = _parse_li_category(d.pop("li_category", UNSET))

        def _parse_li_job_posts_stats(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                li_job_posts_stats_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0.from_dict(data)
                )

                return li_job_posts_stats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiJobPostsStatsType0 | None | Unset, data
            )

        li_job_posts_stats = _parse_li_job_posts_stats(d.pop("li_job_posts_stats", UNSET))

        def _parse_li_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        li_description = _parse_li_description(d.pop("li_description", UNSET))

        def _parse_li_follower_count(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        li_follower_count = _parse_li_follower_count(d.pop("li_follower_count", UNSET))

        def _parse_li_headline(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        li_headline = _parse_li_headline(d.pop("li_headline", UNSET))

        def _parse_li_industries(
            data: object,
        ) -> list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiIndustriesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                li_industries_type_0 = []
                _li_industries_type_0 = data
                for li_industries_type_0_item_data in _li_industries_type_0:
                    li_industries_type_0_item = (
                        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiIndustriesType0Item.from_dict(
                            li_industries_type_0_item_data
                        )
                    )

                    li_industries_type_0.append(li_industries_type_0_item)

                return li_industries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiIndustriesType0Item]
                | None
                | Unset,
                data,
            )

        li_industries = _parse_li_industries(d.pop("li_industries", UNSET))

        def _parse_li_locations(
            data: object,
        ) -> list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiLocationsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                li_locations_type_0 = []
                _li_locations_type_0 = data
                for li_locations_type_0_item_data in _li_locations_type_0:
                    li_locations_type_0_item = (
                        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiLocationsType0Item.from_dict(
                            li_locations_type_0_item_data
                        )
                    )

                    li_locations_type_0.append(li_locations_type_0_item)

                return li_locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiLocationsType0Item]
                | None
                | Unset,
                data,
            )

        li_locations = _parse_li_locations(d.pop("li_locations", UNSET))

        def _parse_li_hero_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        li_hero_image_url = _parse_li_hero_image_url(d.pop("li_hero_image_url", UNSET))

        def _parse_li_similar_page_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                li_similar_page_ids_type_0 = cast(list[str], data)

                return li_similar_page_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        li_similar_page_ids = _parse_li_similar_page_ids(d.pop("li_similar_page_ids", UNSET))

        def _parse_li_affiliated_page_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                li_affiliated_page_ids_type_0 = cast(list[str], data)

                return li_affiliated_page_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        li_affiliated_page_ids = _parse_li_affiliated_page_ids(d.pop("li_affiliated_page_ids", UNSET))

        def _parse_li_is_claimable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        li_is_claimable = _parse_li_is_claimable(d.pop("li_is_claimable", UNSET))

        def _parse_li_is_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        li_is_verified = _parse_li_is_verified(d.pop("li_is_verified", UNSET))

        def _parse_li_is_auto_generated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        li_is_auto_generated = _parse_li_is_auto_generated(d.pop("li_is_auto_generated", UNSET))

        def _parse_li_button_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        li_button_url = _parse_li_button_url(d.pop("li_button_url", UNSET))

        def _parse_li_button_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        li_button_label = _parse_li_button_label(d.pop("li_button_label", UNSET))

        def _parse_li_jobs_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        li_jobs_url = _parse_li_jobs_url(d.pop("li_jobs_url", UNSET))

        def _parse_li_is_messaging_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        li_is_messaging_enabled = _parse_li_is_messaging_enabled(d.pop("li_is_messaging_enabled", UNSET))

        def _parse_li_showcase_page_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                li_showcase_page_ids_type_0 = cast(list[str], data)

                return li_showcase_page_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        li_showcase_page_ids = _parse_li_showcase_page_ids(d.pop("li_showcase_page_ids", UNSET))

        def _parse_employee_count_midpoint(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        employee_count_midpoint = _parse_employee_count_midpoint(d.pop("employee_count_midpoint", UNSET))

        def _parse_headquarters(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                headquarters_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0.from_dict(data)
                )

                return headquarters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHeadquartersType0 | None | Unset, data
            )

        headquarters = _parse_headquarters(d.pop("headquarters", UNSET))

        def _parse_li_specialties(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                li_specialties_type_0 = cast(list[str], data)

                return li_specialties_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        li_specialties = _parse_li_specialties(d.pop("li_specialties", UNSET))

        def _parse_location_consensus(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_consensus_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0.from_dict(
                        data
                    )
                )

                return location_consensus_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationConsensusType0 | None | Unset,
                data,
            )

        location_consensus = _parse_location_consensus(d.pop("location_consensus", UNSET))

        def _parse_locations_stats(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                locations_stats_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0.from_dict(data)
                )

                return locations_stats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLocationsStatsType0 | None | Unset, data
            )

        locations_stats = _parse_locations_stats(d.pop("locations_stats", UNSET))

        def _parse_market_cap_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        market_cap_usd = _parse_market_cap_usd(d.pop("market_cap_usd", UNSET))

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

        def _parse_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                names_type_0 = cast(list[str], data)

                return names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        names = _parse_names(d.pop("names", UNSET))

        def _parse_preferred_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preferred_name = _parse_preferred_name(d.pop("preferred_name", UNSET))

        def _parse_preferred_name_word_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        preferred_name_word_count = _parse_preferred_name_word_count(d.pop("preferred_name_word_count", UNSET))

        def _parse_revenue_estimate(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                revenue_estimate_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0.from_dict(data)
                )

                return revenue_estimate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRevenueEstimateType0 | None | Unset, data
            )

        revenue_estimate = _parse_revenue_estimate(d.pop("revenue_estimate", UNSET))

        def _parse_standard_industries(
            data: object,
        ) -> (
            list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStandardIndustriesType0Item]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                standard_industries_type_0 = []
                _standard_industries_type_0 = data
                for standard_industries_type_0_item_data in _standard_industries_type_0:
                    standard_industries_type_0_item = (
                        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStandardIndustriesType0Item(
                            standard_industries_type_0_item_data
                        )
                    )

                    standard_industries_type_0.append(standard_industries_type_0_item)

                return standard_industries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStandardIndustriesType0Item]
                | None
                | Unset,
                data,
            )

        standard_industries = _parse_standard_industries(d.pop("standard_industries", UNSET))

        def _parse_status_consensus(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_consensus = _parse_status_consensus(d.pop("status_consensus", UNSET))

        def _parse_stock_info_consensus(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stock_info_consensus_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0.from_dict(
                        data
                    )
                )

                return stock_info_consensus_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyStockInfoConsensusType0 | None | Unset,
                data,
            )

        stock_info_consensus = _parse_stock_info_consensus(d.pop("stock_info_consensus", UNSET))

        def _parse_tags(
            data: object,
        ) -> list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTagsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in _tags_type_0:
                    tags_type_0_item = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTagsType0Item(
                        tags_type_0_item_data
                    )

                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTagsType0Item] | None | Unset, data
            )

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_total_funding_consensus(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_funding_consensus = _parse_total_funding_consensus(d.pop("total_funding_consensus", UNSET))

        def _parse_twitter_handles(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                twitter_handles_type_0 = cast(list[str], data)

                return twitter_handles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        twitter_handles = _parse_twitter_handles(d.pop("twitter_handles", UNSET))

        def _parse_websites(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                websites_type_0 = cast(list[str], data)

                return websites_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        websites = _parse_websites(d.pop("websites", UNSET))

        def _parse_wellfound_slugs(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                wellfound_slugs_type_0 = cast(list[str], data)

                return wellfound_slugs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        wellfound_slugs = _parse_wellfound_slugs(d.pop("wellfound_slugs", UNSET))

        def _parse_youtube_urls(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                youtube_urls_type_0 = cast(list[str], data)

                return youtube_urls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        youtube_urls = _parse_youtube_urls(d.pop("youtube_urls", UNSET))

        def _parse_role_count_matches(
            data: object,
        ) -> (
            list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRoleCountMatchesType0Item]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                role_count_matches_type_0 = []
                _role_count_matches_type_0 = data
                for role_count_matches_type_0_item_data in _role_count_matches_type_0:
                    role_count_matches_type_0_item = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRoleCountMatchesType0Item.from_dict(
                        role_count_matches_type_0_item_data
                    )

                    role_count_matches_type_0.append(role_count_matches_type_0_item)

                return role_count_matches_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyRoleCountMatchesType0Item]
                | None
                | Unset,
                data,
            )

        role_count_matches = _parse_role_count_matches(d.pop("role_count_matches", UNSET))

        def _parse_num_matching_locations(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                num_matching_locations_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0.from_dict(
                        data
                    )
                )

                return num_matching_locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyNumMatchingLocationsType0 | None | Unset,
                data,
            )

        num_matching_locations = _parse_num_matching_locations(d.pop("num_matching_locations", UNSET))

        def _parse_linkedin_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                linkedin_ids_type_0 = cast(list[str], data)

                return linkedin_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        linkedin_ids = _parse_linkedin_ids(d.pop("linkedin_ids", UNSET))

        def _parse_last_sort_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_sort_key = _parse_last_sort_key(d.pop("last_sort_key", UNSET))

        def _parse_relevance_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        relevance_score = _parse_relevance_score(d.pop("relevance_score", UNSET))

        def _parse_technology_spend_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        technology_spend_usd = _parse_technology_spend_usd(d.pop("technology_spend_usd", UNSET))

        def _parse_historical_headcount(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                historical_headcount_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0.from_dict(
                        data
                    )
                )

                return historical_headcount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyHistoricalHeadcountType0 | None | Unset,
                data,
            )

        historical_headcount = _parse_historical_headcount(d.pop("historical_headcount", UNSET))

        def _parse_cik_numbers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cik_numbers_type_0 = cast(list[str], data)

                return cik_numbers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cik_numbers = _parse_cik_numbers(d.pop("cik_numbers", UNSET))

        def _parse_cage_codes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cage_codes_type_0 = cast(list[str], data)

                return cage_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cage_codes = _parse_cage_codes(d.pop("cage_codes", UNSET))

        def _parse_duns_numbers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                duns_numbers_type_0 = cast(list[str], data)

                return duns_numbers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        duns_numbers = _parse_duns_numbers(d.pop("duns_numbers", UNSET))

        def _parse_num_li_locations(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        num_li_locations = _parse_num_li_locations(d.pop("num_li_locations", UNSET))

        def _parse_location_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_name = _parse_location_name(d.pop("location_name", UNSET))

        def _parse_crunchbase_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crunchbase_slug = _parse_crunchbase_slug(d.pop("crunchbase_slug", UNSET))

        def _parse_primary_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_role = _parse_primary_role(d.pop("primary_role", UNSET))

        def _parse_roles(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                roles_type_0 = cast(list[str], data)

                return roles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        roles = _parse_roles(d.pop("roles", UNSET))

        def _parse_short_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        short_description = _parse_short_description(d.pop("short_description", UNSET))

        def _parse_long_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        long_description = _parse_long_description(d.pop("long_description", UNSET))

        def _parse_is_subsidiary(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_subsidiary = _parse_is_subsidiary(d.pop("is_subsidiary", UNSET))

        def _parse_parent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent = _parse_parent(d.pop("parent", UNSET))

        def _parse_parent_company(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parent_company_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0.from_dict(data)
                )

                return parent_company_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyParentCompanyType0 | None | Unset, data
            )

        parent_company = _parse_parent_company(d.pop("parent_company", UNSET))

        def _parse_acquired_by(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                acquired_by_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0.from_dict(data)
                )

                return acquired_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquiredByType0 | None | Unset, data
            )

        acquired_by = _parse_acquired_by(d.pop("acquired_by", UNSET))

        def _parse_num_funding_rounds(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        num_funding_rounds = _parse_num_funding_rounds(d.pop("num_funding_rounds", UNSET))

        def _parse_funding_rounds(
            data: object,
        ) -> list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                funding_rounds_type_0 = []
                _funding_rounds_type_0 = data
                for funding_rounds_type_0_item_data in _funding_rounds_type_0:
                    funding_rounds_type_0_item = (
                        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundsType0Item.from_dict(
                            funding_rounds_type_0_item_data
                        )
                    )

                    funding_rounds_type_0.append(funding_rounds_type_0_item)

                return funding_rounds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundsType0Item]
                | None
                | Unset,
                data,
            )

        funding_rounds = _parse_funding_rounds(d.pop("funding_rounds", UNSET))

        def _parse_num_exits(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        num_exits = _parse_num_exits(d.pop("num_exits", UNSET))

        def _parse_investors(
            data: object,
        ) -> list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestorsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                investors_type_0 = []
                _investors_type_0 = data
                for investors_type_0_item_data in _investors_type_0:
                    investors_type_0_item = (
                        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestorsType0Item.from_dict(
                            investors_type_0_item_data
                        )
                    )

                    investors_type_0.append(investors_type_0_item)

                return investors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestorsType0Item] | None | Unset,
                data,
            )

        investors = _parse_investors(d.pop("investors", UNSET))

        def _parse_acquisitions(
            data: object,
        ) -> list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquisitionsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                acquisitions_type_0 = []
                _acquisitions_type_0 = data
                for acquisitions_type_0_item_data in _acquisitions_type_0:
                    acquisitions_type_0_item = (
                        GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquisitionsType0Item.from_dict(
                            acquisitions_type_0_item_data
                        )
                    )

                    acquisitions_type_0.append(acquisitions_type_0_item)

                return acquisitions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyAcquisitionsType0Item]
                | None
                | Unset,
                data,
            )

        acquisitions = _parse_acquisitions(d.pop("acquisitions", UNSET))

        def _parse_best_funding_round(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                best_funding_round_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0.from_dict(data)
                )

                return best_funding_round_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyBestFundingRoundType0 | None | Unset,
                data,
            )

        best_funding_round = _parse_best_funding_round(d.pop("best_funding_round", UNSET))

        def _parse_funding_stage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        funding_stage = _parse_funding_stage(d.pop("funding_stage", UNSET))

        def _parse_linkedin_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_url = _parse_linkedin_url(d.pop("linkedin_url", UNSET))

        def _parse_li_company_type(
            data: object,
        ) -> (
            GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType1
            | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType2Type1
            | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType3Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                li_company_type_type_1 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType1(data)
                )

                return li_company_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                li_company_type_type_2_type_1 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType2Type1(data)
                )

                return li_company_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                li_company_type_type_3_type_1 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType3Type1(data)
                )

                return li_company_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType1
                | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType2Type1
                | GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType3Type1
                | None
                | Unset,
                data,
            )

        li_company_type = _parse_li_company_type(d.pop("li_company_type", UNSET))

        def _parse_employee_trends(
            data: object,
        ) -> (
            list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeTrendsType0Item] | None | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                employee_trends_type_0 = []
                _employee_trends_type_0 = data
                for employee_trends_type_0_item_data in _employee_trends_type_0:
                    employee_trends_type_0_item = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeTrendsType0Item.from_dict(
                        employee_trends_type_0_item_data
                    )

                    employee_trends_type_0.append(employee_trends_type_0_item)

                return employee_trends_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyEmployeeTrendsType0Item]
                | None
                | Unset,
                data,
            )

        employee_trends = _parse_employee_trends(d.pop("employee_trends", UNSET))

        def _parse_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_url = _parse_logo_url(d.pop("logo_url", UNSET))

        def _parse_similar_companies(
            data: object,
        ) -> (
            list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySimilarCompaniesType0Item]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                similar_companies_type_0 = []
                _similar_companies_type_0 = data
                for similar_companies_type_0_item_data in _similar_companies_type_0:
                    similar_companies_type_0_item = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySimilarCompaniesType0Item.from_dict(
                        similar_companies_type_0_item_data
                    )

                    similar_companies_type_0.append(similar_companies_type_0_item)

                return similar_companies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanySimilarCompaniesType0Item]
                | None
                | Unset,
                data,
            )

        similar_companies = _parse_similar_companies(d.pop("similar_companies", UNSET))

        def _parse_full_funding_rounds(
            data: object,
        ) -> (
            list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFullFundingRoundsType0Item]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                full_funding_rounds_type_0 = []
                _full_funding_rounds_type_0 = data
                for full_funding_rounds_type_0_item_data in _full_funding_rounds_type_0:
                    full_funding_rounds_type_0_item = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFullFundingRoundsType0Item.from_dict(
                        full_funding_rounds_type_0_item_data
                    )

                    full_funding_rounds_type_0.append(full_funding_rounds_type_0_item)

                return full_funding_rounds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFullFundingRoundsType0Item]
                | None
                | Unset,
                data,
            )

        full_funding_rounds = _parse_full_funding_rounds(d.pop("full_funding_rounds", UNSET))

        def _parse_funding_round_stats(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                funding_round_stats_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0.from_dict(
                        data
                    )
                )

                return funding_round_stats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyFundingRoundStatsType0 | None | Unset,
                data,
            )

        funding_round_stats = _parse_funding_round_stats(d.pop("funding_round_stats", UNSET))

        def _parse_investment_stats(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                investment_stats_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0.from_dict(data)
                )

                return investment_stats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyInvestmentStatsType0 | None | Unset, data
            )

        investment_stats = _parse_investment_stats(d.pop("investment_stats", UNSET))

        def _parse_is_investor(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_investor = _parse_is_investor(d.pop("is_investor", UNSET))

        def _parse_investor_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        investor_type = _parse_investor_type(d.pop("investor_type", UNSET))

        def _parse_investor_categories(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                investor_categories_type_0 = cast(list[str], data)

                return investor_categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        investor_categories = _parse_investor_categories(d.pop("investor_categories", UNSET))

        def _parse_technologies_used(
            data: object,
        ) -> (
            list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTechnologiesUsedType0Item]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                technologies_used_type_0 = []
                _technologies_used_type_0 = data
                for technologies_used_type_0_item_data in _technologies_used_type_0:
                    technologies_used_type_0_item = GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTechnologiesUsedType0Item.from_dict(
                        technologies_used_type_0_item_data
                    )

                    technologies_used_type_0.append(technologies_used_type_0_item)

                return technologies_used_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyTechnologiesUsedType0Item]
                | None
                | Unset,
                data,
            )

        technologies_used = _parse_technologies_used(d.pop("technologies_used", UNSET))

        def _parse_platforms(
            data: object,
        ) -> GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                platforms_type_0 = (
                    GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0.from_dict(data)
                )

                return platforms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyPlatformsType0 | None | Unset, data
            )

        platforms = _parse_platforms(d.pop("platforms", UNSET))

        get_saved_search_run_companies_response_200_output_companies_item_company = cls(
            linkedin_id=linkedin_id,
            accelerator_statuses=accelerator_statuses,
            accelerators=accelerators,
            blog_urls=blog_urls,
            custom_data=custom_data,
            domains=domains,
            emails=emails,
            phone_numbers=phone_numbers,
            employee_count_consensus=employee_count_consensus,
            facebook_urls=facebook_urls,
            fortune_rankings=fortune_rankings,
            vesting_schedules=vesting_schedules,
            salary_levels=salary_levels,
            founded_on_consensus=founded_on_consensus,
            github_usernames=github_usernames,
            instagram_handles=instagram_handles,
            latest_funding_consensus=latest_funding_consensus,
            linkedin_slugs=linkedin_slugs,
            linkedin_primary_slug=linkedin_primary_slug,
            li_org_id=li_org_id,
            li_category=li_category,
            li_job_posts_stats=li_job_posts_stats,
            li_description=li_description,
            li_follower_count=li_follower_count,
            li_headline=li_headline,
            li_industries=li_industries,
            li_locations=li_locations,
            li_hero_image_url=li_hero_image_url,
            li_similar_page_ids=li_similar_page_ids,
            li_affiliated_page_ids=li_affiliated_page_ids,
            li_is_claimable=li_is_claimable,
            li_is_verified=li_is_verified,
            li_is_auto_generated=li_is_auto_generated,
            li_button_url=li_button_url,
            li_button_label=li_button_label,
            li_jobs_url=li_jobs_url,
            li_is_messaging_enabled=li_is_messaging_enabled,
            li_showcase_page_ids=li_showcase_page_ids,
            employee_count_midpoint=employee_count_midpoint,
            headquarters=headquarters,
            li_specialties=li_specialties,
            location_consensus=location_consensus,
            locations_stats=locations_stats,
            market_cap_usd=market_cap_usd,
            naics_codes=naics_codes,
            names=names,
            preferred_name=preferred_name,
            preferred_name_word_count=preferred_name_word_count,
            revenue_estimate=revenue_estimate,
            standard_industries=standard_industries,
            status_consensus=status_consensus,
            stock_info_consensus=stock_info_consensus,
            tags=tags,
            total_funding_consensus=total_funding_consensus,
            twitter_handles=twitter_handles,
            websites=websites,
            wellfound_slugs=wellfound_slugs,
            youtube_urls=youtube_urls,
            role_count_matches=role_count_matches,
            num_matching_locations=num_matching_locations,
            linkedin_ids=linkedin_ids,
            last_sort_key=last_sort_key,
            relevance_score=relevance_score,
            technology_spend_usd=technology_spend_usd,
            historical_headcount=historical_headcount,
            cik_numbers=cik_numbers,
            cage_codes=cage_codes,
            duns_numbers=duns_numbers,
            num_li_locations=num_li_locations,
            location_name=location_name,
            crunchbase_slug=crunchbase_slug,
            primary_role=primary_role,
            roles=roles,
            short_description=short_description,
            long_description=long_description,
            is_subsidiary=is_subsidiary,
            parent=parent,
            parent_company=parent_company,
            acquired_by=acquired_by,
            num_funding_rounds=num_funding_rounds,
            funding_rounds=funding_rounds,
            num_exits=num_exits,
            investors=investors,
            acquisitions=acquisitions,
            best_funding_round=best_funding_round,
            funding_stage=funding_stage,
            linkedin_url=linkedin_url,
            li_company_type=li_company_type,
            employee_trends=employee_trends,
            logo_url=logo_url,
            similar_companies=similar_companies,
            full_funding_rounds=full_funding_rounds,
            funding_round_stats=funding_round_stats,
            investment_stats=investment_stats,
            is_investor=is_investor,
            investor_type=investor_type,
            investor_categories=investor_categories,
            technologies_used=technologies_used,
            platforms=platforms,
        )

        get_saved_search_run_companies_response_200_output_companies_item_company.additional_properties = d
        return get_saved_search_run_companies_response_200_output_companies_item_company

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
