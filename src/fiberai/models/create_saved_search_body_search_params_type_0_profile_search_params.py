from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_approx_age_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_certifications_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_company_match_mode_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_company_match_mode_type_1 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_country_3_letter_code_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_current_jobs_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_education_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_education_v2_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_employment_type_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_exact_profile_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_exact_profile_v2_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_experience_industry_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_fuzzy_name_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_headline_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_industry_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_industry_v2_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_categories_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_function_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_1 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_2 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_title_v2_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_title_v3_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_jobs_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_joined_linked_in_at_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_joined_linked_in_at_type_1 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keyword_search_options_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keywords_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keywords_v2_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_languages_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_left_stealth_at_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_left_stealth_at_type_1 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_location_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_num_connections_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_num_followers_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_past_job_text_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_past_jobs_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_publications_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_seniority_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_sort_type_0_item import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSortType0Item,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_at_company_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_at_company_type_1 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_in_role_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_in_role_type_1 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_state_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_stealth_v2_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_stealth_v2_type_1 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_tags_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_time_zone_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_unemployment_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0,
    )
    from ..models.create_saved_search_body_search_params_type_0_profile_search_params_years_of_experience_type_0 import (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0,
    )


T = TypeVar("T", bound="CreateSavedSearchBodySearchParamsType0ProfileSearchParams")


@_attrs_define
class CreateSavedSearchBodySearchParamsType0ProfileSearchParams:
    """The profile search parameters. Uses the same schema as the profile search endpoint.

    Attributes:
        country_3_letter_code (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0 | None |
            Unset):
        num_connections (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0 | None | Unset):
        num_followers (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0 | None | Unset):
        approx_age (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0 | None | Unset):
        keywords (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0 | None | Unset):
        keywords_v2 (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0 | None | Unset):
        keyword_search_options (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0 |
            None | Unset):
        job_title_v2 (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0 | None | Unset):
        job_function (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0 | None | Unset):
        exact_profile (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0 | None | Unset):
        exact_profile_v2 (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0 | None | Unset):
        started_in_role (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0 |
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1 | None | Unset):
        started_at_company (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0 |
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1 | None | Unset):
        location (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0 | None | Unset):
        languages (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0 | None | Unset):
        left_stealth_at (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0 |
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1 | None | Unset):
        is_in_stealth (bool | None | Unset):
        stealth_v2 (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0 |
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1 | None | Unset):
        education_v2 (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0 | None | Unset):
        job_status (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0 |
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1 |
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2 | None | Unset):
        time_zone (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0 | None | Unset):
        past_job_text (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0 | None | Unset):
        fuzzy_name (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0 | None | Unset):
        company_match_mode (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0 |
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1 | None | Unset):
        years_of_experience (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0 | None |
            Unset):
        job_title_v3 (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0 | None | Unset):
        headline (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0 | None | Unset):
        seniority (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0 | None | Unset):
        job_categories (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0 | None | Unset):
        experience_industry (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0 | None |
            Unset):
        open_to_work (bool | None | Unset):
        is_hiring (bool | None | Unset):
        has_profile_picture (bool | None | Unset):
        state (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0 | None | Unset):
        certifications (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0 | None | Unset):
        publications (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0 | None | Unset):
        has_no_education (bool | None | Unset):
        employment_type (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0 | None | Unset):
        is_top_voice (bool | None | Unset):
        has_premium (bool | None | Unset):
        is_influencer (bool | None | Unset):
        industry (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0 | None | Unset):
        industry_v2 (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0 | None | Unset):
        is_verified (bool | None | Unset):
        joined_linked_in_at (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0 |
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1 | None | Unset):
        unemployment (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0 | None | Unset):
        has_any_email_on_file (bool | None | Unset):
        has_work_email_on_file (bool | None | Unset):
        has_personal_email_on_file (bool | None | Unset):
        has_phone_on_file (bool | None | Unset):
        get_detailed_education (bool | None | Unset): Whether to include deep details about each educational item, like
            the school's LinkedIn URL, website, location, etc. That'll be put in the detailedEducation array. This slows
            down the API call, so only enable this if you need it. Default: False.
        get_detailed_work_experience (bool | None | Unset): Whether to include deep details about each work experience
            item, like the company's LinkedIn URL, website, location, etc. That'll be put in the detailedWorkExperience
            array. This slows down the API call, so only enable this if you need it. Default: False.
        tags (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0 | None | Unset): Filter by Fiber-
            assigned person tags (e.g. student, c-suite, phd, second-time-founder).
        education (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0 | None | Unset): Filter by
            education. Every condition in an entry — school (LinkedIn ID, URL, or domain), degree, keywords (free text over
            degree, field of study, activities, and notes), school-name keywords, start and finish dates, and student status
            — must hold on the same education record. `isCurrentlyStudent: false` excludes anyone currently studying
            anywhere, not just at the entry's school.
        jobs (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0 | None | Unset): Filter by work
            experience. Each entry can name a company (LinkedIn org ID, URL, slug, domain, or company name), job titles, job
            categories (tagged function or specialty entries, the same shape as the top-level jobCategories filter), a job
            function from the older list, a seniority, or any combination, all matched against the same experience, with its
            own tenure (status). Each entry can also carry startedWithin / endedWithin date windows (absolute or relative,
            the same window format the top-level date filters use) that apply to that same experience's start or end date —
            e.g. a current role at a named company that started in the last 24 months; endedWithin requires a status of past
            or any. A company name that can't be matched is skipped; if that leaves nothing to match, no one matches.
            Because each entry has its own status, allOf can combine a current role with a past one, e.g. currently in Sales
            AND previously in Engineering: allOf [{jobCategories: {anyOf: [{type: 'function', value: 'Sales'}]}, status:
            'current'}, {jobCategories: {anyOf: [{type: 'function', value: 'Engineering'}]}, status: 'past'}]. Coverage: job
            categories and seniority are populated on a growing share of the index, and less often on past roles than
            current ones, so category and seniority entries return fewer people than the population they describe. Entries
            AND with the top-level jobCategories, jobFunction and seniority filters, which stay scoped by jobStatus.
            Replaces the deprecated pastJobs and currentJobs fields. Prefer jobs alone during migration — sending jobs
            together with pastJobs or currentJobs ANDs them as separate query clauses.
        past_jobs (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0 | None | Unset): Deprecated.
            Use jobs with status: 'past' instead.
        current_jobs (CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0 | None | Unset):
            Deprecated. Use jobs with status: 'current' instead.
        sort (list[CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSortType0Item] | None | Unset): Sort order
            for people results. Clauses are applied in order. Omit to use the default ranking. Note: changing the sort
            invalidates any existing cursor — start a new pagination run when the sort changes.
    """

    country_3_letter_code: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0 | None | Unset
    ) = UNSET
    num_connections: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0 | None | Unset = UNSET
    num_followers: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0 | None | Unset = UNSET
    approx_age: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0 | None | Unset = UNSET
    keywords: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0 | None | Unset = UNSET
    keywords_v2: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0 | None | Unset = UNSET
    keyword_search_options: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0 | None | Unset
    ) = UNSET
    job_title_v2: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0 | None | Unset = UNSET
    job_function: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0 | None | Unset = UNSET
    exact_profile: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0 | None | Unset = UNSET
    exact_profile_v2: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0 | None | Unset = (
        UNSET
    )
    started_in_role: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0
        | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1
        | None
        | Unset
    ) = UNSET
    started_at_company: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0
        | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1
        | None
        | Unset
    ) = UNSET
    location: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0 | None | Unset = UNSET
    languages: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0 | None | Unset = UNSET
    left_stealth_at: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0
        | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1
        | None
        | Unset
    ) = UNSET
    is_in_stealth: bool | None | Unset = UNSET
    stealth_v2: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0
        | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1
        | None
        | Unset
    ) = UNSET
    education_v2: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0 | None | Unset = UNSET
    job_status: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0
        | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1
        | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2
        | None
        | Unset
    ) = UNSET
    time_zone: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0 | None | Unset = UNSET
    past_job_text: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0 | None | Unset = UNSET
    fuzzy_name: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0 | None | Unset = UNSET
    company_match_mode: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0
        | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1
        | None
        | Unset
    ) = UNSET
    years_of_experience: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0 | None | Unset
    ) = UNSET
    job_title_v3: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0 | None | Unset = UNSET
    headline: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0 | None | Unset = UNSET
    seniority: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0 | None | Unset = UNSET
    job_categories: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0 | None | Unset = UNSET
    experience_industry: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0 | None | Unset
    ) = UNSET
    open_to_work: bool | None | Unset = UNSET
    is_hiring: bool | None | Unset = UNSET
    has_profile_picture: bool | None | Unset = UNSET
    state: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0 | None | Unset = UNSET
    certifications: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0 | None | Unset = UNSET
    publications: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0 | None | Unset = UNSET
    has_no_education: bool | None | Unset = UNSET
    employment_type: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0 | None | Unset = UNSET
    is_top_voice: bool | None | Unset = UNSET
    has_premium: bool | None | Unset = UNSET
    is_influencer: bool | None | Unset = UNSET
    industry: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0 | None | Unset = UNSET
    industry_v2: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0 | None | Unset = UNSET
    is_verified: bool | None | Unset = UNSET
    joined_linked_in_at: (
        CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0
        | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1
        | None
        | Unset
    ) = UNSET
    unemployment: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0 | None | Unset = UNSET
    has_any_email_on_file: bool | None | Unset = UNSET
    has_work_email_on_file: bool | None | Unset = UNSET
    has_personal_email_on_file: bool | None | Unset = UNSET
    has_phone_on_file: bool | None | Unset = UNSET
    get_detailed_education: bool | None | Unset = False
    get_detailed_work_experience: bool | None | Unset = False
    tags: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0 | None | Unset = UNSET
    education: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0 | None | Unset = UNSET
    jobs: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0 | None | Unset = UNSET
    past_jobs: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0 | None | Unset = UNSET
    current_jobs: CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0 | None | Unset = UNSET
    sort: list[CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSortType0Item] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_approx_age_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_certifications_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_company_match_mode_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_company_match_mode_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_country_3_letter_code_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_current_jobs_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_education_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_education_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_employment_type_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_exact_profile_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_exact_profile_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_experience_industry_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_fuzzy_name_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_headline_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_industry_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_industry_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_categories_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_function_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_2 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_title_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_title_v3_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_jobs_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_joined_linked_in_at_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_joined_linked_in_at_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keyword_search_options_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keywords_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keywords_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_languages_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_left_stealth_at_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_left_stealth_at_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_location_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_num_connections_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_num_followers_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_past_job_text_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_past_jobs_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_publications_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_seniority_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_at_company_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_at_company_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_in_role_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_in_role_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_state_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_stealth_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_stealth_v2_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_tags_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_time_zone_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_unemployment_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_years_of_experience_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0,  # noqa: PLC0415
        )

        country_3_letter_code: dict[str, Any] | None | Unset
        if isinstance(self.country_3_letter_code, Unset):
            country_3_letter_code = UNSET
        elif isinstance(
            self.country_3_letter_code, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0
        ):
            country_3_letter_code = self.country_3_letter_code.to_dict()
        else:
            country_3_letter_code = self.country_3_letter_code

        num_connections: dict[str, Any] | None | Unset
        if isinstance(self.num_connections, Unset):
            num_connections = UNSET
        elif isinstance(
            self.num_connections, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0
        ):
            num_connections = self.num_connections.to_dict()
        else:
            num_connections = self.num_connections

        num_followers: dict[str, Any] | None | Unset
        if isinstance(self.num_followers, Unset):
            num_followers = UNSET
        elif isinstance(self.num_followers, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0):
            num_followers = self.num_followers.to_dict()
        else:
            num_followers = self.num_followers

        approx_age: dict[str, Any] | None | Unset
        if isinstance(self.approx_age, Unset):
            approx_age = UNSET
        elif isinstance(self.approx_age, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0):
            approx_age = self.approx_age.to_dict()
        else:
            approx_age = self.approx_age

        keywords: dict[str, Any] | None | Unset
        if isinstance(self.keywords, Unset):
            keywords = UNSET
        elif isinstance(self.keywords, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0):
            keywords = self.keywords.to_dict()
        else:
            keywords = self.keywords

        keywords_v2: dict[str, Any] | None | Unset
        if isinstance(self.keywords_v2, Unset):
            keywords_v2 = UNSET
        elif isinstance(self.keywords_v2, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0):
            keywords_v2 = self.keywords_v2.to_dict()
        else:
            keywords_v2 = self.keywords_v2

        keyword_search_options: dict[str, Any] | None | Unset
        if isinstance(self.keyword_search_options, Unset):
            keyword_search_options = UNSET
        elif isinstance(
            self.keyword_search_options,
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0,
        ):
            keyword_search_options = self.keyword_search_options.to_dict()
        else:
            keyword_search_options = self.keyword_search_options

        job_title_v2: dict[str, Any] | None | Unset
        if isinstance(self.job_title_v2, Unset):
            job_title_v2 = UNSET
        elif isinstance(self.job_title_v2, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0):
            job_title_v2 = self.job_title_v2.to_dict()
        else:
            job_title_v2 = self.job_title_v2

        job_function: dict[str, Any] | None | Unset
        if isinstance(self.job_function, Unset):
            job_function = UNSET
        elif isinstance(self.job_function, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0):
            job_function = self.job_function.to_dict()
        else:
            job_function = self.job_function

        exact_profile: dict[str, Any] | None | Unset
        if isinstance(self.exact_profile, Unset):
            exact_profile = UNSET
        elif isinstance(self.exact_profile, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0):
            exact_profile = self.exact_profile.to_dict()
        else:
            exact_profile = self.exact_profile

        exact_profile_v2: dict[str, Any] | None | Unset
        if isinstance(self.exact_profile_v2, Unset):
            exact_profile_v2 = UNSET
        elif isinstance(
            self.exact_profile_v2, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0
        ):
            exact_profile_v2 = self.exact_profile_v2.to_dict()
        else:
            exact_profile_v2 = self.exact_profile_v2

        started_in_role: dict[str, Any] | None | Unset
        if isinstance(self.started_in_role, Unset):
            started_in_role = UNSET
        elif isinstance(
            self.started_in_role, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0
        ):
            started_in_role = self.started_in_role.to_dict()
        elif isinstance(
            self.started_in_role, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1
        ):
            started_in_role = self.started_in_role.to_dict()
        else:
            started_in_role = self.started_in_role

        started_at_company: dict[str, Any] | None | Unset
        if isinstance(self.started_at_company, Unset):
            started_at_company = UNSET
        elif isinstance(
            self.started_at_company, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0
        ):
            started_at_company = self.started_at_company.to_dict()
        elif isinstance(
            self.started_at_company, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1
        ):
            started_at_company = self.started_at_company.to_dict()
        else:
            started_at_company = self.started_at_company

        location: dict[str, Any] | None | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        elif isinstance(self.location, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0):
            location = self.location.to_dict()
        else:
            location = self.location

        languages: dict[str, Any] | None | Unset
        if isinstance(self.languages, Unset):
            languages = UNSET
        elif isinstance(self.languages, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0):
            languages = self.languages.to_dict()
        else:
            languages = self.languages

        left_stealth_at: dict[str, Any] | None | Unset
        if isinstance(self.left_stealth_at, Unset):
            left_stealth_at = UNSET
        elif isinstance(
            self.left_stealth_at, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0
        ):
            left_stealth_at = self.left_stealth_at.to_dict()
        elif isinstance(
            self.left_stealth_at, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1
        ):
            left_stealth_at = self.left_stealth_at.to_dict()
        else:
            left_stealth_at = self.left_stealth_at

        is_in_stealth: bool | None | Unset
        if isinstance(self.is_in_stealth, Unset):
            is_in_stealth = UNSET
        else:
            is_in_stealth = self.is_in_stealth

        stealth_v2: dict[str, Any] | None | Unset
        if isinstance(self.stealth_v2, Unset):
            stealth_v2 = UNSET
        elif isinstance(self.stealth_v2, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0):
            stealth_v2 = self.stealth_v2.to_dict()
        elif isinstance(self.stealth_v2, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1):
            stealth_v2 = self.stealth_v2.to_dict()
        else:
            stealth_v2 = self.stealth_v2

        education_v2: dict[str, Any] | None | Unset
        if isinstance(self.education_v2, Unset):
            education_v2 = UNSET
        elif isinstance(self.education_v2, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0):
            education_v2 = self.education_v2.to_dict()
        else:
            education_v2 = self.education_v2

        job_status: dict[str, Any] | None | Unset
        if isinstance(self.job_status, Unset):
            job_status = UNSET
        elif isinstance(self.job_status, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0):
            job_status = self.job_status.to_dict()
        elif isinstance(self.job_status, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1):
            job_status = self.job_status.to_dict()
        elif isinstance(self.job_status, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2):
            job_status = self.job_status.to_dict()
        else:
            job_status = self.job_status

        time_zone: dict[str, Any] | None | Unset
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        elif isinstance(self.time_zone, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0):
            time_zone = self.time_zone.to_dict()
        else:
            time_zone = self.time_zone

        past_job_text: dict[str, Any] | None | Unset
        if isinstance(self.past_job_text, Unset):
            past_job_text = UNSET
        elif isinstance(self.past_job_text, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0):
            past_job_text = self.past_job_text.to_dict()
        else:
            past_job_text = self.past_job_text

        fuzzy_name: dict[str, Any] | None | Unset
        if isinstance(self.fuzzy_name, Unset):
            fuzzy_name = UNSET
        elif isinstance(self.fuzzy_name, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0):
            fuzzy_name = self.fuzzy_name.to_dict()
        else:
            fuzzy_name = self.fuzzy_name

        company_match_mode: dict[str, Any] | None | Unset
        if isinstance(self.company_match_mode, Unset):
            company_match_mode = UNSET
        elif isinstance(
            self.company_match_mode, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0
        ):
            company_match_mode = self.company_match_mode.to_dict()
        elif isinstance(
            self.company_match_mode, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1
        ):
            company_match_mode = self.company_match_mode.to_dict()
        else:
            company_match_mode = self.company_match_mode

        years_of_experience: dict[str, Any] | None | Unset
        if isinstance(self.years_of_experience, Unset):
            years_of_experience = UNSET
        elif isinstance(
            self.years_of_experience, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0
        ):
            years_of_experience = self.years_of_experience.to_dict()
        else:
            years_of_experience = self.years_of_experience

        job_title_v3: dict[str, Any] | None | Unset
        if isinstance(self.job_title_v3, Unset):
            job_title_v3 = UNSET
        elif isinstance(self.job_title_v3, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0):
            job_title_v3 = self.job_title_v3.to_dict()
        else:
            job_title_v3 = self.job_title_v3

        headline: dict[str, Any] | None | Unset
        if isinstance(self.headline, Unset):
            headline = UNSET
        elif isinstance(self.headline, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0):
            headline = self.headline.to_dict()
        else:
            headline = self.headline

        seniority: dict[str, Any] | None | Unset
        if isinstance(self.seniority, Unset):
            seniority = UNSET
        elif isinstance(self.seniority, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0):
            seniority = self.seniority.to_dict()
        else:
            seniority = self.seniority

        job_categories: dict[str, Any] | None | Unset
        if isinstance(self.job_categories, Unset):
            job_categories = UNSET
        elif isinstance(
            self.job_categories, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0
        ):
            job_categories = self.job_categories.to_dict()
        else:
            job_categories = self.job_categories

        experience_industry: dict[str, Any] | None | Unset
        if isinstance(self.experience_industry, Unset):
            experience_industry = UNSET
        elif isinstance(
            self.experience_industry, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0
        ):
            experience_industry = self.experience_industry.to_dict()
        else:
            experience_industry = self.experience_industry

        open_to_work: bool | None | Unset
        if isinstance(self.open_to_work, Unset):
            open_to_work = UNSET
        else:
            open_to_work = self.open_to_work

        is_hiring: bool | None | Unset
        if isinstance(self.is_hiring, Unset):
            is_hiring = UNSET
        else:
            is_hiring = self.is_hiring

        has_profile_picture: bool | None | Unset
        if isinstance(self.has_profile_picture, Unset):
            has_profile_picture = UNSET
        else:
            has_profile_picture = self.has_profile_picture

        state: dict[str, Any] | None | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        elif isinstance(self.state, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0):
            state = self.state.to_dict()
        else:
            state = self.state

        certifications: dict[str, Any] | None | Unset
        if isinstance(self.certifications, Unset):
            certifications = UNSET
        elif isinstance(
            self.certifications, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0
        ):
            certifications = self.certifications.to_dict()
        else:
            certifications = self.certifications

        publications: dict[str, Any] | None | Unset
        if isinstance(self.publications, Unset):
            publications = UNSET
        elif isinstance(self.publications, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0):
            publications = self.publications.to_dict()
        else:
            publications = self.publications

        has_no_education: bool | None | Unset
        if isinstance(self.has_no_education, Unset):
            has_no_education = UNSET
        else:
            has_no_education = self.has_no_education

        employment_type: dict[str, Any] | None | Unset
        if isinstance(self.employment_type, Unset):
            employment_type = UNSET
        elif isinstance(
            self.employment_type, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0
        ):
            employment_type = self.employment_type.to_dict()
        else:
            employment_type = self.employment_type

        is_top_voice: bool | None | Unset
        if isinstance(self.is_top_voice, Unset):
            is_top_voice = UNSET
        else:
            is_top_voice = self.is_top_voice

        has_premium: bool | None | Unset
        if isinstance(self.has_premium, Unset):
            has_premium = UNSET
        else:
            has_premium = self.has_premium

        is_influencer: bool | None | Unset
        if isinstance(self.is_influencer, Unset):
            is_influencer = UNSET
        else:
            is_influencer = self.is_influencer

        industry: dict[str, Any] | None | Unset
        if isinstance(self.industry, Unset):
            industry = UNSET
        elif isinstance(self.industry, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0):
            industry = self.industry.to_dict()
        else:
            industry = self.industry

        industry_v2: dict[str, Any] | None | Unset
        if isinstance(self.industry_v2, Unset):
            industry_v2 = UNSET
        elif isinstance(self.industry_v2, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0):
            industry_v2 = self.industry_v2.to_dict()
        else:
            industry_v2 = self.industry_v2

        is_verified: bool | None | Unset
        if isinstance(self.is_verified, Unset):
            is_verified = UNSET
        else:
            is_verified = self.is_verified

        joined_linked_in_at: dict[str, Any] | None | Unset
        if isinstance(self.joined_linked_in_at, Unset):
            joined_linked_in_at = UNSET
        elif isinstance(
            self.joined_linked_in_at, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0
        ):
            joined_linked_in_at = self.joined_linked_in_at.to_dict()
        elif isinstance(
            self.joined_linked_in_at, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1
        ):
            joined_linked_in_at = self.joined_linked_in_at.to_dict()
        else:
            joined_linked_in_at = self.joined_linked_in_at

        unemployment: dict[str, Any] | None | Unset
        if isinstance(self.unemployment, Unset):
            unemployment = UNSET
        elif isinstance(self.unemployment, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0):
            unemployment = self.unemployment.to_dict()
        else:
            unemployment = self.unemployment

        has_any_email_on_file: bool | None | Unset
        if isinstance(self.has_any_email_on_file, Unset):
            has_any_email_on_file = UNSET
        else:
            has_any_email_on_file = self.has_any_email_on_file

        has_work_email_on_file: bool | None | Unset
        if isinstance(self.has_work_email_on_file, Unset):
            has_work_email_on_file = UNSET
        else:
            has_work_email_on_file = self.has_work_email_on_file

        has_personal_email_on_file: bool | None | Unset
        if isinstance(self.has_personal_email_on_file, Unset):
            has_personal_email_on_file = UNSET
        else:
            has_personal_email_on_file = self.has_personal_email_on_file

        has_phone_on_file: bool | None | Unset
        if isinstance(self.has_phone_on_file, Unset):
            has_phone_on_file = UNSET
        else:
            has_phone_on_file = self.has_phone_on_file

        get_detailed_education: bool | None | Unset
        if isinstance(self.get_detailed_education, Unset):
            get_detailed_education = UNSET
        else:
            get_detailed_education = self.get_detailed_education

        get_detailed_work_experience: bool | None | Unset
        if isinstance(self.get_detailed_work_experience, Unset):
            get_detailed_work_experience = UNSET
        else:
            get_detailed_work_experience = self.get_detailed_work_experience

        tags: dict[str, Any] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0):
            tags = self.tags.to_dict()
        else:
            tags = self.tags

        education: dict[str, Any] | None | Unset
        if isinstance(self.education, Unset):
            education = UNSET
        elif isinstance(self.education, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0):
            education = self.education.to_dict()
        else:
            education = self.education

        jobs: dict[str, Any] | None | Unset
        if isinstance(self.jobs, Unset):
            jobs = UNSET
        elif isinstance(self.jobs, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0):
            jobs = self.jobs.to_dict()
        else:
            jobs = self.jobs

        past_jobs: dict[str, Any] | None | Unset
        if isinstance(self.past_jobs, Unset):
            past_jobs = UNSET
        elif isinstance(self.past_jobs, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0):
            past_jobs = self.past_jobs.to_dict()
        else:
            past_jobs = self.past_jobs

        current_jobs: dict[str, Any] | None | Unset
        if isinstance(self.current_jobs, Unset):
            current_jobs = UNSET
        elif isinstance(self.current_jobs, CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0):
            current_jobs = self.current_jobs.to_dict()
        else:
            current_jobs = self.current_jobs

        sort: list[dict[str, Any]] | None | Unset
        if isinstance(self.sort, Unset):
            sort = UNSET
        elif isinstance(self.sort, list):
            sort = []
            for sort_type_0_item_data in self.sort:
                sort_type_0_item = sort_type_0_item_data.to_dict()
                sort.append(sort_type_0_item)

        else:
            sort = self.sort

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if country_3_letter_code is not UNSET:
            field_dict["country3LetterCode"] = country_3_letter_code
        if num_connections is not UNSET:
            field_dict["numConnections"] = num_connections
        if num_followers is not UNSET:
            field_dict["numFollowers"] = num_followers
        if approx_age is not UNSET:
            field_dict["approxAge"] = approx_age
        if keywords is not UNSET:
            field_dict["keywords"] = keywords
        if keywords_v2 is not UNSET:
            field_dict["keywordsV2"] = keywords_v2
        if keyword_search_options is not UNSET:
            field_dict["keywordSearchOptions"] = keyword_search_options
        if job_title_v2 is not UNSET:
            field_dict["jobTitleV2"] = job_title_v2
        if job_function is not UNSET:
            field_dict["jobFunction"] = job_function
        if exact_profile is not UNSET:
            field_dict["exactProfile"] = exact_profile
        if exact_profile_v2 is not UNSET:
            field_dict["exactProfileV2"] = exact_profile_v2
        if started_in_role is not UNSET:
            field_dict["startedInRole"] = started_in_role
        if started_at_company is not UNSET:
            field_dict["startedAtCompany"] = started_at_company
        if location is not UNSET:
            field_dict["location"] = location
        if languages is not UNSET:
            field_dict["languages"] = languages
        if left_stealth_at is not UNSET:
            field_dict["leftStealthAt"] = left_stealth_at
        if is_in_stealth is not UNSET:
            field_dict["isInStealth"] = is_in_stealth
        if stealth_v2 is not UNSET:
            field_dict["stealthV2"] = stealth_v2
        if education_v2 is not UNSET:
            field_dict["educationV2"] = education_v2
        if job_status is not UNSET:
            field_dict["jobStatus"] = job_status
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if past_job_text is not UNSET:
            field_dict["pastJobText"] = past_job_text
        if fuzzy_name is not UNSET:
            field_dict["fuzzyName"] = fuzzy_name
        if company_match_mode is not UNSET:
            field_dict["companyMatchMode"] = company_match_mode
        if years_of_experience is not UNSET:
            field_dict["yearsOfExperience"] = years_of_experience
        if job_title_v3 is not UNSET:
            field_dict["jobTitleV3"] = job_title_v3
        if headline is not UNSET:
            field_dict["headline"] = headline
        if seniority is not UNSET:
            field_dict["seniority"] = seniority
        if job_categories is not UNSET:
            field_dict["jobCategories"] = job_categories
        if experience_industry is not UNSET:
            field_dict["experienceIndustry"] = experience_industry
        if open_to_work is not UNSET:
            field_dict["openToWork"] = open_to_work
        if is_hiring is not UNSET:
            field_dict["isHiring"] = is_hiring
        if has_profile_picture is not UNSET:
            field_dict["hasProfilePicture"] = has_profile_picture
        if state is not UNSET:
            field_dict["state"] = state
        if certifications is not UNSET:
            field_dict["certifications"] = certifications
        if publications is not UNSET:
            field_dict["publications"] = publications
        if has_no_education is not UNSET:
            field_dict["hasNoEducation"] = has_no_education
        if employment_type is not UNSET:
            field_dict["employmentType"] = employment_type
        if is_top_voice is not UNSET:
            field_dict["isTopVoice"] = is_top_voice
        if has_premium is not UNSET:
            field_dict["hasPremium"] = has_premium
        if is_influencer is not UNSET:
            field_dict["isInfluencer"] = is_influencer
        if industry is not UNSET:
            field_dict["industry"] = industry
        if industry_v2 is not UNSET:
            field_dict["industryV2"] = industry_v2
        if is_verified is not UNSET:
            field_dict["isVerified"] = is_verified
        if joined_linked_in_at is not UNSET:
            field_dict["joinedLinkedInAt"] = joined_linked_in_at
        if unemployment is not UNSET:
            field_dict["unemployment"] = unemployment
        if has_any_email_on_file is not UNSET:
            field_dict["hasAnyEmailOnFile"] = has_any_email_on_file
        if has_work_email_on_file is not UNSET:
            field_dict["hasWorkEmailOnFile"] = has_work_email_on_file
        if has_personal_email_on_file is not UNSET:
            field_dict["hasPersonalEmailOnFile"] = has_personal_email_on_file
        if has_phone_on_file is not UNSET:
            field_dict["hasPhoneOnFile"] = has_phone_on_file
        if get_detailed_education is not UNSET:
            field_dict["getDetailedEducation"] = get_detailed_education
        if get_detailed_work_experience is not UNSET:
            field_dict["getDetailedWorkExperience"] = get_detailed_work_experience
        if tags is not UNSET:
            field_dict["tags"] = tags
        if education is not UNSET:
            field_dict["education"] = education
        if jobs is not UNSET:
            field_dict["jobs"] = jobs
        if past_jobs is not UNSET:
            field_dict["pastJobs"] = past_jobs
        if current_jobs is not UNSET:
            field_dict["currentJobs"] = current_jobs
        if sort is not UNSET:
            field_dict["sort"] = sort

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_approx_age_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_certifications_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_company_match_mode_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_company_match_mode_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_country_3_letter_code_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_current_jobs_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_education_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_education_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_employment_type_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_exact_profile_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_exact_profile_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_experience_industry_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_fuzzy_name_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_headline_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_industry_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_industry_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_categories_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_function_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_status_type_2 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_title_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_job_title_v3_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_jobs_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_joined_linked_in_at_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_joined_linked_in_at_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keyword_search_options_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keywords_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_keywords_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_languages_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_left_stealth_at_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_left_stealth_at_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_location_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_num_connections_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_num_followers_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_past_job_text_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_past_jobs_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_publications_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_seniority_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_sort_type_0_item import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSortType0Item,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_at_company_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_at_company_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_in_role_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_started_in_role_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_state_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_stealth_v2_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_stealth_v2_type_1 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_tags_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_time_zone_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_unemployment_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0,  # noqa: PLC0415
        )
        from ..models.create_saved_search_body_search_params_type_0_profile_search_params_years_of_experience_type_0 import (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_country_3_letter_code(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                country_3_letter_code_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0.from_dict(data)
                )

                return country_3_letter_code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCountry3LetterCodeType0 | None | Unset, data
            )

        country_3_letter_code = _parse_country_3_letter_code(d.pop("country3LetterCode", UNSET))

        def _parse_num_connections(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                num_connections_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0.from_dict(data)
                )

                return num_connections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumConnectionsType0 | None | Unset, data
            )

        num_connections = _parse_num_connections(d.pop("numConnections", UNSET))

        def _parse_num_followers(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                num_followers_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0.from_dict(data)
                )

                return num_followers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsNumFollowersType0 | None | Unset, data)

        num_followers = _parse_num_followers(d.pop("numFollowers", UNSET))

        def _parse_approx_age(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                approx_age_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0.from_dict(
                    data
                )

                return approx_age_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsApproxAgeType0 | None | Unset, data)

        approx_age = _parse_approx_age(d.pop("approxAge", UNSET))

        def _parse_keywords(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                keywords_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0.from_dict(data)

                return keywords_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsType0 | None | Unset, data)

        keywords = _parse_keywords(d.pop("keywords", UNSET))

        def _parse_keywords_v2(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                keywords_v2_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0.from_dict(
                    data
                )

                return keywords_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordsV2Type0 | None | Unset, data)

        keywords_v2 = _parse_keywords_v2(d.pop("keywordsV2", UNSET))

        def _parse_keyword_search_options(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                keyword_search_options_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0.from_dict(data)
                )

                return keyword_search_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsKeywordSearchOptionsType0 | None | Unset, data
            )

        keyword_search_options = _parse_keyword_search_options(d.pop("keywordSearchOptions", UNSET))

        def _parse_job_title_v2(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_title_v2_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0.from_dict(data)
                )

                return job_title_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV2Type0 | None | Unset, data)

        job_title_v2 = _parse_job_title_v2(d.pop("jobTitleV2", UNSET))

        def _parse_job_function(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_function_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0.from_dict(data)
                )

                return job_function_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobFunctionType0 | None | Unset, data)

        job_function = _parse_job_function(d.pop("jobFunction", UNSET))

        def _parse_exact_profile(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                exact_profile_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0.from_dict(data)
                )

                return exact_profile_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileType0 | None | Unset, data)

        exact_profile = _parse_exact_profile(d.pop("exactProfile", UNSET))

        def _parse_exact_profile_v2(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                exact_profile_v2_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0.from_dict(data)
                )

                return exact_profile_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExactProfileV2Type0 | None | Unset, data
            )

        exact_profile_v2 = _parse_exact_profile_v2(d.pop("exactProfileV2", UNSET))

        def _parse_started_in_role(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0
            | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                started_in_role_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0.from_dict(data)
                )

                return started_in_role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                started_in_role_type_1 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1.from_dict(data)
                )

                return started_in_role_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType0
                | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedInRoleType1
                | None
                | Unset,
                data,
            )

        started_in_role = _parse_started_in_role(d.pop("startedInRole", UNSET))

        def _parse_started_at_company(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0
            | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                started_at_company_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0.from_dict(data)
                )

                return started_at_company_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                started_at_company_type_1 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1.from_dict(data)
                )

                return started_at_company_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType0
                | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStartedAtCompanyType1
                | None
                | Unset,
                data,
            )

        started_at_company = _parse_started_at_company(d.pop("startedAtCompany", UNSET))

        def _parse_location(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0.from_dict(data)

                return location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLocationType0 | None | Unset, data)

        location = _parse_location(d.pop("location", UNSET))

        def _parse_languages(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                languages_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0.from_dict(
                    data
                )

                return languages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLanguagesType0 | None | Unset, data)

        languages = _parse_languages(d.pop("languages", UNSET))

        def _parse_left_stealth_at(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0
            | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                left_stealth_at_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0.from_dict(data)
                )

                return left_stealth_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                left_stealth_at_type_1 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1.from_dict(data)
                )

                return left_stealth_at_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType0
                | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsLeftStealthAtType1
                | None
                | Unset,
                data,
            )

        left_stealth_at = _parse_left_stealth_at(d.pop("leftStealthAt", UNSET))

        def _parse_is_in_stealth(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_in_stealth = _parse_is_in_stealth(d.pop("isInStealth", UNSET))

        def _parse_stealth_v2(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0
            | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stealth_v2_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0.from_dict(
                    data
                )

                return stealth_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stealth_v2_type_1 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1.from_dict(
                    data
                )

                return stealth_v2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type0
                | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStealthV2Type1
                | None
                | Unset,
                data,
            )

        stealth_v2 = _parse_stealth_v2(d.pop("stealthV2", UNSET))

        def _parse_education_v2(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                education_v2_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0.from_dict(data)
                )

                return education_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationV2Type0 | None | Unset, data)

        education_v2 = _parse_education_v2(d.pop("educationV2", UNSET))

        def _parse_job_status(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0
            | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1
            | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_status_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0.from_dict(
                    data
                )

                return job_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_status_type_1 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1.from_dict(
                    data
                )

                return job_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_status_type_2 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2.from_dict(
                    data
                )

                return job_status_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType0
                | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType1
                | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobStatusType2
                | None
                | Unset,
                data,
            )

        job_status = _parse_job_status(d.pop("jobStatus", UNSET))

        def _parse_time_zone(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                time_zone_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0.from_dict(
                    data
                )

                return time_zone_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTimeZoneType0 | None | Unset, data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))

        def _parse_past_job_text(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                past_job_text_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0.from_dict(data)
                )

                return past_job_text_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobTextType0 | None | Unset, data)

        past_job_text = _parse_past_job_text(d.pop("pastJobText", UNSET))

        def _parse_fuzzy_name(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fuzzy_name_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0.from_dict(
                    data
                )

                return fuzzy_name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsFuzzyNameType0 | None | Unset, data)

        fuzzy_name = _parse_fuzzy_name(d.pop("fuzzyName", UNSET))

        def _parse_company_match_mode(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0
            | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_match_mode_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0.from_dict(data)
                )

                return company_match_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_match_mode_type_1 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1.from_dict(data)
                )

                return company_match_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType0
                | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCompanyMatchModeType1
                | None
                | Unset,
                data,
            )

        company_match_mode = _parse_company_match_mode(d.pop("companyMatchMode", UNSET))

        def _parse_years_of_experience(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                years_of_experience_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0.from_dict(data)
                )

                return years_of_experience_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsYearsOfExperienceType0 | None | Unset, data
            )

        years_of_experience = _parse_years_of_experience(d.pop("yearsOfExperience", UNSET))

        def _parse_job_title_v3(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_title_v3_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0.from_dict(data)
                )

                return job_title_v3_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobTitleV3Type0 | None | Unset, data)

        job_title_v3 = _parse_job_title_v3(d.pop("jobTitleV3", UNSET))

        def _parse_headline(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                headline_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0.from_dict(data)

                return headline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsHeadlineType0 | None | Unset, data)

        headline = _parse_headline(d.pop("headline", UNSET))

        def _parse_seniority(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seniority_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0.from_dict(
                    data
                )

                return seniority_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSeniorityType0 | None | Unset, data)

        seniority = _parse_seniority(d.pop("seniority", UNSET))

        def _parse_job_categories(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_categories_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0.from_dict(data)
                )

                return job_categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobCategoriesType0 | None | Unset, data
            )

        job_categories = _parse_job_categories(d.pop("jobCategories", UNSET))

        def _parse_experience_industry(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                experience_industry_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0.from_dict(data)
                )

                return experience_industry_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsExperienceIndustryType0 | None | Unset, data
            )

        experience_industry = _parse_experience_industry(d.pop("experienceIndustry", UNSET))

        def _parse_open_to_work(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        open_to_work = _parse_open_to_work(d.pop("openToWork", UNSET))

        def _parse_is_hiring(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_hiring = _parse_is_hiring(d.pop("isHiring", UNSET))

        def _parse_has_profile_picture(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_profile_picture = _parse_has_profile_picture(d.pop("hasProfilePicture", UNSET))

        def _parse_state(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                state_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0.from_dict(data)

                return state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsStateType0 | None | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_certifications(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                certifications_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0.from_dict(data)
                )

                return certifications_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCertificationsType0 | None | Unset, data
            )

        certifications = _parse_certifications(d.pop("certifications", UNSET))

        def _parse_publications(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                publications_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0.from_dict(data)
                )

                return publications_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPublicationsType0 | None | Unset, data)

        publications = _parse_publications(d.pop("publications", UNSET))

        def _parse_has_no_education(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_no_education = _parse_has_no_education(d.pop("hasNoEducation", UNSET))

        def _parse_employment_type(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                employment_type_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0.from_dict(data)
                )

                return employment_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEmploymentTypeType0 | None | Unset, data
            )

        employment_type = _parse_employment_type(d.pop("employmentType", UNSET))

        def _parse_is_top_voice(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_top_voice = _parse_is_top_voice(d.pop("isTopVoice", UNSET))

        def _parse_has_premium(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_premium = _parse_has_premium(d.pop("hasPremium", UNSET))

        def _parse_is_influencer(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_influencer = _parse_is_influencer(d.pop("isInfluencer", UNSET))

        def _parse_industry(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                industry_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0.from_dict(data)

                return industry_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryType0 | None | Unset, data)

        industry = _parse_industry(d.pop("industry", UNSET))

        def _parse_industry_v2(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                industry_v2_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0.from_dict(
                    data
                )

                return industry_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsIndustryV2Type0 | None | Unset, data)

        industry_v2 = _parse_industry_v2(d.pop("industryV2", UNSET))

        def _parse_is_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_verified = _parse_is_verified(d.pop("isVerified", UNSET))

        def _parse_joined_linked_in_at(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0
            | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                joined_linked_in_at_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0.from_dict(data)
                )

                return joined_linked_in_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                joined_linked_in_at_type_1 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1.from_dict(data)
                )

                return joined_linked_in_at_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType0
                | CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJoinedLinkedInAtType1
                | None
                | Unset,
                data,
            )

        joined_linked_in_at = _parse_joined_linked_in_at(d.pop("joinedLinkedInAt", UNSET))

        def _parse_unemployment(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unemployment_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0.from_dict(data)
                )

                return unemployment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsUnemploymentType0 | None | Unset, data)

        unemployment = _parse_unemployment(d.pop("unemployment", UNSET))

        def _parse_has_any_email_on_file(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_any_email_on_file = _parse_has_any_email_on_file(d.pop("hasAnyEmailOnFile", UNSET))

        def _parse_has_work_email_on_file(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_work_email_on_file = _parse_has_work_email_on_file(d.pop("hasWorkEmailOnFile", UNSET))

        def _parse_has_personal_email_on_file(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_personal_email_on_file = _parse_has_personal_email_on_file(d.pop("hasPersonalEmailOnFile", UNSET))

        def _parse_has_phone_on_file(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_phone_on_file = _parse_has_phone_on_file(d.pop("hasPhoneOnFile", UNSET))

        def _parse_get_detailed_education(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        get_detailed_education = _parse_get_detailed_education(d.pop("getDetailedEducation", UNSET))

        def _parse_get_detailed_work_experience(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        get_detailed_work_experience = _parse_get_detailed_work_experience(d.pop("getDetailedWorkExperience", UNSET))

        def _parse_tags(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tags_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0.from_dict(data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsTagsType0 | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_education(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                education_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0.from_dict(
                    data
                )

                return education_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsEducationType0 | None | Unset, data)

        education = _parse_education(d.pop("education", UNSET))

        def _parse_jobs(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                jobs_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0.from_dict(data)

                return jobs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsJobsType0 | None | Unset, data)

        jobs = _parse_jobs(d.pop("jobs", UNSET))

        def _parse_past_jobs(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                past_jobs_type_0 = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0.from_dict(
                    data
                )

                return past_jobs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsPastJobsType0 | None | Unset, data)

        past_jobs = _parse_past_jobs(d.pop("pastJobs", UNSET))

        def _parse_current_jobs(
            data: object,
        ) -> CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_jobs_type_0 = (
                    CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0.from_dict(data)
                )

                return current_jobs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSavedSearchBodySearchParamsType0ProfileSearchParamsCurrentJobsType0 | None | Unset, data)

        current_jobs = _parse_current_jobs(d.pop("currentJobs", UNSET))

        def _parse_sort(
            data: object,
        ) -> list[CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSortType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sort_type_0 = []
                _sort_type_0 = data
                for sort_type_0_item_data in _sort_type_0:
                    sort_type_0_item = CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSortType0Item.from_dict(
                        sort_type_0_item_data
                    )

                    sort_type_0.append(sort_type_0_item)

                return sort_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[CreateSavedSearchBodySearchParamsType0ProfileSearchParamsSortType0Item] | None | Unset, data
            )

        sort = _parse_sort(d.pop("sort", UNSET))

        create_saved_search_body_search_params_type_0_profile_search_params = cls(
            country_3_letter_code=country_3_letter_code,
            num_connections=num_connections,
            num_followers=num_followers,
            approx_age=approx_age,
            keywords=keywords,
            keywords_v2=keywords_v2,
            keyword_search_options=keyword_search_options,
            job_title_v2=job_title_v2,
            job_function=job_function,
            exact_profile=exact_profile,
            exact_profile_v2=exact_profile_v2,
            started_in_role=started_in_role,
            started_at_company=started_at_company,
            location=location,
            languages=languages,
            left_stealth_at=left_stealth_at,
            is_in_stealth=is_in_stealth,
            stealth_v2=stealth_v2,
            education_v2=education_v2,
            job_status=job_status,
            time_zone=time_zone,
            past_job_text=past_job_text,
            fuzzy_name=fuzzy_name,
            company_match_mode=company_match_mode,
            years_of_experience=years_of_experience,
            job_title_v3=job_title_v3,
            headline=headline,
            seniority=seniority,
            job_categories=job_categories,
            experience_industry=experience_industry,
            open_to_work=open_to_work,
            is_hiring=is_hiring,
            has_profile_picture=has_profile_picture,
            state=state,
            certifications=certifications,
            publications=publications,
            has_no_education=has_no_education,
            employment_type=employment_type,
            is_top_voice=is_top_voice,
            has_premium=has_premium,
            is_influencer=is_influencer,
            industry=industry,
            industry_v2=industry_v2,
            is_verified=is_verified,
            joined_linked_in_at=joined_linked_in_at,
            unemployment=unemployment,
            has_any_email_on_file=has_any_email_on_file,
            has_work_email_on_file=has_work_email_on_file,
            has_personal_email_on_file=has_personal_email_on_file,
            has_phone_on_file=has_phone_on_file,
            get_detailed_education=get_detailed_education,
            get_detailed_work_experience=get_detailed_work_experience,
            tags=tags,
            education=education,
            jobs=jobs,
            past_jobs=past_jobs,
            current_jobs=current_jobs,
            sort=sort,
        )

        return create_saved_search_body_search_params_type_0_profile_search_params
