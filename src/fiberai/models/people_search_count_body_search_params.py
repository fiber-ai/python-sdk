from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.people_search_count_body_search_params_approx_age_type_0 import (
        PeopleSearchCountBodySearchParamsApproxAgeType0,
    )
    from ..models.people_search_count_body_search_params_certifications_type_0 import (
        PeopleSearchCountBodySearchParamsCertificationsType0,
    )
    from ..models.people_search_count_body_search_params_company_match_mode_type_0 import (
        PeopleSearchCountBodySearchParamsCompanyMatchModeType0,
    )
    from ..models.people_search_count_body_search_params_company_match_mode_type_1 import (
        PeopleSearchCountBodySearchParamsCompanyMatchModeType1,
    )
    from ..models.people_search_count_body_search_params_country_3_letter_code_type_0 import (
        PeopleSearchCountBodySearchParamsCountry3LetterCodeType0,
    )
    from ..models.people_search_count_body_search_params_current_jobs_type_0 import (
        PeopleSearchCountBodySearchParamsCurrentJobsType0,
    )
    from ..models.people_search_count_body_search_params_education_type_0 import (
        PeopleSearchCountBodySearchParamsEducationType0,
    )
    from ..models.people_search_count_body_search_params_education_v2_type_0 import (
        PeopleSearchCountBodySearchParamsEducationV2Type0,
    )
    from ..models.people_search_count_body_search_params_employment_type_type_0 import (
        PeopleSearchCountBodySearchParamsEmploymentTypeType0,
    )
    from ..models.people_search_count_body_search_params_exact_profile_type_0 import (
        PeopleSearchCountBodySearchParamsExactProfileType0,
    )
    from ..models.people_search_count_body_search_params_exact_profile_v2_type_0 import (
        PeopleSearchCountBodySearchParamsExactProfileV2Type0,
    )
    from ..models.people_search_count_body_search_params_experience_industry_type_0 import (
        PeopleSearchCountBodySearchParamsExperienceIndustryType0,
    )
    from ..models.people_search_count_body_search_params_fuzzy_name_type_0 import (
        PeopleSearchCountBodySearchParamsFuzzyNameType0,
    )
    from ..models.people_search_count_body_search_params_headline_type_0 import (
        PeopleSearchCountBodySearchParamsHeadlineType0,
    )
    from ..models.people_search_count_body_search_params_industry_type_0 import (
        PeopleSearchCountBodySearchParamsIndustryType0,
    )
    from ..models.people_search_count_body_search_params_industry_v2_type_0 import (
        PeopleSearchCountBodySearchParamsIndustryV2Type0,
    )
    from ..models.people_search_count_body_search_params_job_categories_type_0 import (
        PeopleSearchCountBodySearchParamsJobCategoriesType0,
    )
    from ..models.people_search_count_body_search_params_job_function_type_0 import (
        PeopleSearchCountBodySearchParamsJobFunctionType0,
    )
    from ..models.people_search_count_body_search_params_job_status_type_0 import (
        PeopleSearchCountBodySearchParamsJobStatusType0,
    )
    from ..models.people_search_count_body_search_params_job_status_type_1 import (
        PeopleSearchCountBodySearchParamsJobStatusType1,
    )
    from ..models.people_search_count_body_search_params_job_status_type_2 import (
        PeopleSearchCountBodySearchParamsJobStatusType2,
    )
    from ..models.people_search_count_body_search_params_job_title_v2_type_0 import (
        PeopleSearchCountBodySearchParamsJobTitleV2Type0,
    )
    from ..models.people_search_count_body_search_params_job_title_v3_type_0 import (
        PeopleSearchCountBodySearchParamsJobTitleV3Type0,
    )
    from ..models.people_search_count_body_search_params_jobs_type_0 import PeopleSearchCountBodySearchParamsJobsType0
    from ..models.people_search_count_body_search_params_joined_linked_in_at_type_0 import (
        PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0,
    )
    from ..models.people_search_count_body_search_params_joined_linked_in_at_type_1 import (
        PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1,
    )
    from ..models.people_search_count_body_search_params_keyword_search_options_type_0 import (
        PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0,
    )
    from ..models.people_search_count_body_search_params_keywords_type_0 import (
        PeopleSearchCountBodySearchParamsKeywordsType0,
    )
    from ..models.people_search_count_body_search_params_keywords_v2_type_0 import (
        PeopleSearchCountBodySearchParamsKeywordsV2Type0,
    )
    from ..models.people_search_count_body_search_params_languages_type_0 import (
        PeopleSearchCountBodySearchParamsLanguagesType0,
    )
    from ..models.people_search_count_body_search_params_left_stealth_at_type_0 import (
        PeopleSearchCountBodySearchParamsLeftStealthAtType0,
    )
    from ..models.people_search_count_body_search_params_left_stealth_at_type_1 import (
        PeopleSearchCountBodySearchParamsLeftStealthAtType1,
    )
    from ..models.people_search_count_body_search_params_location_type_0 import (
        PeopleSearchCountBodySearchParamsLocationType0,
    )
    from ..models.people_search_count_body_search_params_num_connections_type_0 import (
        PeopleSearchCountBodySearchParamsNumConnectionsType0,
    )
    from ..models.people_search_count_body_search_params_num_followers_type_0 import (
        PeopleSearchCountBodySearchParamsNumFollowersType0,
    )
    from ..models.people_search_count_body_search_params_past_job_text_type_0 import (
        PeopleSearchCountBodySearchParamsPastJobTextType0,
    )
    from ..models.people_search_count_body_search_params_past_jobs_type_0 import (
        PeopleSearchCountBodySearchParamsPastJobsType0,
    )
    from ..models.people_search_count_body_search_params_publications_type_0 import (
        PeopleSearchCountBodySearchParamsPublicationsType0,
    )
    from ..models.people_search_count_body_search_params_seniority_type_0 import (
        PeopleSearchCountBodySearchParamsSeniorityType0,
    )
    from ..models.people_search_count_body_search_params_sort_type_0_item import (
        PeopleSearchCountBodySearchParamsSortType0Item,
    )
    from ..models.people_search_count_body_search_params_started_at_company_type_0 import (
        PeopleSearchCountBodySearchParamsStartedAtCompanyType0,
    )
    from ..models.people_search_count_body_search_params_started_at_company_type_1 import (
        PeopleSearchCountBodySearchParamsStartedAtCompanyType1,
    )
    from ..models.people_search_count_body_search_params_started_in_role_type_0 import (
        PeopleSearchCountBodySearchParamsStartedInRoleType0,
    )
    from ..models.people_search_count_body_search_params_started_in_role_type_1 import (
        PeopleSearchCountBodySearchParamsStartedInRoleType1,
    )
    from ..models.people_search_count_body_search_params_state_type_0 import PeopleSearchCountBodySearchParamsStateType0
    from ..models.people_search_count_body_search_params_stealth_v2_type_0 import (
        PeopleSearchCountBodySearchParamsStealthV2Type0,
    )
    from ..models.people_search_count_body_search_params_stealth_v2_type_1 import (
        PeopleSearchCountBodySearchParamsStealthV2Type1,
    )
    from ..models.people_search_count_body_search_params_tags_type_0 import PeopleSearchCountBodySearchParamsTagsType0
    from ..models.people_search_count_body_search_params_time_zone_type_0 import (
        PeopleSearchCountBodySearchParamsTimeZoneType0,
    )
    from ..models.people_search_count_body_search_params_unemployment_type_0 import (
        PeopleSearchCountBodySearchParamsUnemploymentType0,
    )
    from ..models.people_search_count_body_search_params_years_of_experience_type_0 import (
        PeopleSearchCountBodySearchParamsYearsOfExperienceType0,
    )


T = TypeVar("T", bound="PeopleSearchCountBodySearchParams")


@_attrs_define
class PeopleSearchCountBodySearchParams:
    """Search parameters for people search.

    Attributes:
        country_3_letter_code (None | PeopleSearchCountBodySearchParamsCountry3LetterCodeType0 | Unset):
        num_connections (None | PeopleSearchCountBodySearchParamsNumConnectionsType0 | Unset):
        num_followers (None | PeopleSearchCountBodySearchParamsNumFollowersType0 | Unset):
        approx_age (None | PeopleSearchCountBodySearchParamsApproxAgeType0 | Unset):
        keywords (None | PeopleSearchCountBodySearchParamsKeywordsType0 | Unset):
        keywords_v2 (None | PeopleSearchCountBodySearchParamsKeywordsV2Type0 | Unset):
        keyword_search_options (None | PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0 | Unset):
        job_title_v2 (None | PeopleSearchCountBodySearchParamsJobTitleV2Type0 | Unset):
        job_function (None | PeopleSearchCountBodySearchParamsJobFunctionType0 | Unset):
        exact_profile (None | PeopleSearchCountBodySearchParamsExactProfileType0 | Unset):
        exact_profile_v2 (None | PeopleSearchCountBodySearchParamsExactProfileV2Type0 | Unset):
        started_in_role (None | PeopleSearchCountBodySearchParamsStartedInRoleType0 |
            PeopleSearchCountBodySearchParamsStartedInRoleType1 | Unset):
        started_at_company (None | PeopleSearchCountBodySearchParamsStartedAtCompanyType0 |
            PeopleSearchCountBodySearchParamsStartedAtCompanyType1 | Unset):
        location (None | PeopleSearchCountBodySearchParamsLocationType0 | Unset):
        languages (None | PeopleSearchCountBodySearchParamsLanguagesType0 | Unset):
        left_stealth_at (None | PeopleSearchCountBodySearchParamsLeftStealthAtType0 |
            PeopleSearchCountBodySearchParamsLeftStealthAtType1 | Unset):
        is_in_stealth (bool | None | Unset):
        stealth_v2 (None | PeopleSearchCountBodySearchParamsStealthV2Type0 |
            PeopleSearchCountBodySearchParamsStealthV2Type1 | Unset):
        education_v2 (None | PeopleSearchCountBodySearchParamsEducationV2Type0 | Unset):
        job_status (None | PeopleSearchCountBodySearchParamsJobStatusType0 |
            PeopleSearchCountBodySearchParamsJobStatusType1 | PeopleSearchCountBodySearchParamsJobStatusType2 | Unset):
        time_zone (None | PeopleSearchCountBodySearchParamsTimeZoneType0 | Unset):
        past_job_text (None | PeopleSearchCountBodySearchParamsPastJobTextType0 | Unset):
        fuzzy_name (None | PeopleSearchCountBodySearchParamsFuzzyNameType0 | Unset):
        company_match_mode (None | PeopleSearchCountBodySearchParamsCompanyMatchModeType0 |
            PeopleSearchCountBodySearchParamsCompanyMatchModeType1 | Unset):
        years_of_experience (None | PeopleSearchCountBodySearchParamsYearsOfExperienceType0 | Unset):
        job_title_v3 (None | PeopleSearchCountBodySearchParamsJobTitleV3Type0 | Unset):
        headline (None | PeopleSearchCountBodySearchParamsHeadlineType0 | Unset):
        seniority (None | PeopleSearchCountBodySearchParamsSeniorityType0 | Unset):
        job_categories (None | PeopleSearchCountBodySearchParamsJobCategoriesType0 | Unset):
        experience_industry (None | PeopleSearchCountBodySearchParamsExperienceIndustryType0 | Unset):
        open_to_work (bool | None | Unset):
        is_hiring (bool | None | Unset):
        has_profile_picture (bool | None | Unset):
        state (None | PeopleSearchCountBodySearchParamsStateType0 | Unset):
        certifications (None | PeopleSearchCountBodySearchParamsCertificationsType0 | Unset):
        publications (None | PeopleSearchCountBodySearchParamsPublicationsType0 | Unset):
        has_no_education (bool | None | Unset):
        employment_type (None | PeopleSearchCountBodySearchParamsEmploymentTypeType0 | Unset):
        is_top_voice (bool | None | Unset):
        has_premium (bool | None | Unset):
        is_influencer (bool | None | Unset):
        industry (None | PeopleSearchCountBodySearchParamsIndustryType0 | Unset):
        industry_v2 (None | PeopleSearchCountBodySearchParamsIndustryV2Type0 | Unset):
        is_verified (bool | None | Unset):
        joined_linked_in_at (None | PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0 |
            PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1 | Unset):
        unemployment (None | PeopleSearchCountBodySearchParamsUnemploymentType0 | Unset):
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
        tags (None | PeopleSearchCountBodySearchParamsTagsType0 | Unset): Filter by Fiber-assigned person tags (e.g.
            student, c-suite, phd, second-time-founder).
        education (None | PeopleSearchCountBodySearchParamsEducationType0 | Unset): Filter by education. Every condition
            in an entry — school (LinkedIn ID, URL, or domain), degree, keywords (free text over degree, field of study,
            activities, and notes), school-name keywords, start and finish dates, and student status — must hold on the same
            education record. `isCurrentlyStudent: false` excludes anyone currently studying anywhere, not just at the
            entry's school.
        jobs (None | PeopleSearchCountBodySearchParamsJobsType0 | Unset): Filter by work experience. Each entry can name
            a company (LinkedIn org ID, URL, slug, domain, or company name), job titles, job categories (tagged function or
            specialty entries, the same shape as the top-level jobCategories filter), a job function from the older list, a
            seniority, or any combination, all matched against the same experience, with its own tenure (status). Each entry
            can also carry startedWithin / endedWithin date windows (absolute or relative, the same window format the top-
            level date filters use) that apply to that same experience's start or end date — e.g. a current role at a named
            company that started in the last 24 months; endedWithin requires a status of past or any. A company name that
            can't be matched is skipped; if that leaves nothing to match, no one matches. Because each entry has its own
            status, allOf can combine a current role with a past one, e.g. currently in Sales AND previously in Engineering:
            allOf [{jobCategories: {anyOf: [{type: 'function', value: 'Sales'}]}, status: 'current'}, {jobCategories:
            {anyOf: [{type: 'function', value: 'Engineering'}]}, status: 'past'}]. Coverage: job categories and seniority
            are populated on a growing share of the index, and less often on past roles than current ones, so category and
            seniority entries return fewer people than the population they describe. Entries AND with the top-level
            jobCategories, jobFunction and seniority filters, which stay scoped by jobStatus. Replaces the deprecated
            pastJobs and currentJobs fields. Prefer jobs alone during migration — sending jobs together with pastJobs or
            currentJobs ANDs them as separate query clauses.
        past_jobs (None | PeopleSearchCountBodySearchParamsPastJobsType0 | Unset): Deprecated. Use jobs with status:
            'past' instead.
        current_jobs (None | PeopleSearchCountBodySearchParamsCurrentJobsType0 | Unset): Deprecated. Use jobs with
            status: 'current' instead.
        sort (list[PeopleSearchCountBodySearchParamsSortType0Item] | None | Unset): Sort order for people results.
            Clauses are applied in order. Omit to use the default ranking. Note: changing the sort invalidates any existing
            cursor — start a new pagination run when the sort changes.
    """

    country_3_letter_code: None | PeopleSearchCountBodySearchParamsCountry3LetterCodeType0 | Unset = UNSET
    num_connections: None | PeopleSearchCountBodySearchParamsNumConnectionsType0 | Unset = UNSET
    num_followers: None | PeopleSearchCountBodySearchParamsNumFollowersType0 | Unset = UNSET
    approx_age: None | PeopleSearchCountBodySearchParamsApproxAgeType0 | Unset = UNSET
    keywords: None | PeopleSearchCountBodySearchParamsKeywordsType0 | Unset = UNSET
    keywords_v2: None | PeopleSearchCountBodySearchParamsKeywordsV2Type0 | Unset = UNSET
    keyword_search_options: None | PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0 | Unset = UNSET
    job_title_v2: None | PeopleSearchCountBodySearchParamsJobTitleV2Type0 | Unset = UNSET
    job_function: None | PeopleSearchCountBodySearchParamsJobFunctionType0 | Unset = UNSET
    exact_profile: None | PeopleSearchCountBodySearchParamsExactProfileType0 | Unset = UNSET
    exact_profile_v2: None | PeopleSearchCountBodySearchParamsExactProfileV2Type0 | Unset = UNSET
    started_in_role: (
        None
        | PeopleSearchCountBodySearchParamsStartedInRoleType0
        | PeopleSearchCountBodySearchParamsStartedInRoleType1
        | Unset
    ) = UNSET
    started_at_company: (
        None
        | PeopleSearchCountBodySearchParamsStartedAtCompanyType0
        | PeopleSearchCountBodySearchParamsStartedAtCompanyType1
        | Unset
    ) = UNSET
    location: None | PeopleSearchCountBodySearchParamsLocationType0 | Unset = UNSET
    languages: None | PeopleSearchCountBodySearchParamsLanguagesType0 | Unset = UNSET
    left_stealth_at: (
        None
        | PeopleSearchCountBodySearchParamsLeftStealthAtType0
        | PeopleSearchCountBodySearchParamsLeftStealthAtType1
        | Unset
    ) = UNSET
    is_in_stealth: bool | None | Unset = UNSET
    stealth_v2: (
        None | PeopleSearchCountBodySearchParamsStealthV2Type0 | PeopleSearchCountBodySearchParamsStealthV2Type1 | Unset
    ) = UNSET
    education_v2: None | PeopleSearchCountBodySearchParamsEducationV2Type0 | Unset = UNSET
    job_status: (
        None
        | PeopleSearchCountBodySearchParamsJobStatusType0
        | PeopleSearchCountBodySearchParamsJobStatusType1
        | PeopleSearchCountBodySearchParamsJobStatusType2
        | Unset
    ) = UNSET
    time_zone: None | PeopleSearchCountBodySearchParamsTimeZoneType0 | Unset = UNSET
    past_job_text: None | PeopleSearchCountBodySearchParamsPastJobTextType0 | Unset = UNSET
    fuzzy_name: None | PeopleSearchCountBodySearchParamsFuzzyNameType0 | Unset = UNSET
    company_match_mode: (
        None
        | PeopleSearchCountBodySearchParamsCompanyMatchModeType0
        | PeopleSearchCountBodySearchParamsCompanyMatchModeType1
        | Unset
    ) = UNSET
    years_of_experience: None | PeopleSearchCountBodySearchParamsYearsOfExperienceType0 | Unset = UNSET
    job_title_v3: None | PeopleSearchCountBodySearchParamsJobTitleV3Type0 | Unset = UNSET
    headline: None | PeopleSearchCountBodySearchParamsHeadlineType0 | Unset = UNSET
    seniority: None | PeopleSearchCountBodySearchParamsSeniorityType0 | Unset = UNSET
    job_categories: None | PeopleSearchCountBodySearchParamsJobCategoriesType0 | Unset = UNSET
    experience_industry: None | PeopleSearchCountBodySearchParamsExperienceIndustryType0 | Unset = UNSET
    open_to_work: bool | None | Unset = UNSET
    is_hiring: bool | None | Unset = UNSET
    has_profile_picture: bool | None | Unset = UNSET
    state: None | PeopleSearchCountBodySearchParamsStateType0 | Unset = UNSET
    certifications: None | PeopleSearchCountBodySearchParamsCertificationsType0 | Unset = UNSET
    publications: None | PeopleSearchCountBodySearchParamsPublicationsType0 | Unset = UNSET
    has_no_education: bool | None | Unset = UNSET
    employment_type: None | PeopleSearchCountBodySearchParamsEmploymentTypeType0 | Unset = UNSET
    is_top_voice: bool | None | Unset = UNSET
    has_premium: bool | None | Unset = UNSET
    is_influencer: bool | None | Unset = UNSET
    industry: None | PeopleSearchCountBodySearchParamsIndustryType0 | Unset = UNSET
    industry_v2: None | PeopleSearchCountBodySearchParamsIndustryV2Type0 | Unset = UNSET
    is_verified: bool | None | Unset = UNSET
    joined_linked_in_at: (
        None
        | PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0
        | PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1
        | Unset
    ) = UNSET
    unemployment: None | PeopleSearchCountBodySearchParamsUnemploymentType0 | Unset = UNSET
    has_any_email_on_file: bool | None | Unset = UNSET
    has_work_email_on_file: bool | None | Unset = UNSET
    has_personal_email_on_file: bool | None | Unset = UNSET
    has_phone_on_file: bool | None | Unset = UNSET
    get_detailed_education: bool | None | Unset = False
    get_detailed_work_experience: bool | None | Unset = False
    tags: None | PeopleSearchCountBodySearchParamsTagsType0 | Unset = UNSET
    education: None | PeopleSearchCountBodySearchParamsEducationType0 | Unset = UNSET
    jobs: None | PeopleSearchCountBodySearchParamsJobsType0 | Unset = UNSET
    past_jobs: None | PeopleSearchCountBodySearchParamsPastJobsType0 | Unset = UNSET
    current_jobs: None | PeopleSearchCountBodySearchParamsCurrentJobsType0 | Unset = UNSET
    sort: list[PeopleSearchCountBodySearchParamsSortType0Item] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.people_search_count_body_search_params_approx_age_type_0 import (
            PeopleSearchCountBodySearchParamsApproxAgeType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_certifications_type_0 import (
            PeopleSearchCountBodySearchParamsCertificationsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_company_match_mode_type_0 import (
            PeopleSearchCountBodySearchParamsCompanyMatchModeType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_company_match_mode_type_1 import (
            PeopleSearchCountBodySearchParamsCompanyMatchModeType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_country_3_letter_code_type_0 import (
            PeopleSearchCountBodySearchParamsCountry3LetterCodeType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_current_jobs_type_0 import (
            PeopleSearchCountBodySearchParamsCurrentJobsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_education_type_0 import (
            PeopleSearchCountBodySearchParamsEducationType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_education_v2_type_0 import (
            PeopleSearchCountBodySearchParamsEducationV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_employment_type_type_0 import (
            PeopleSearchCountBodySearchParamsEmploymentTypeType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_exact_profile_type_0 import (
            PeopleSearchCountBodySearchParamsExactProfileType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_exact_profile_v2_type_0 import (
            PeopleSearchCountBodySearchParamsExactProfileV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_experience_industry_type_0 import (
            PeopleSearchCountBodySearchParamsExperienceIndustryType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_fuzzy_name_type_0 import (
            PeopleSearchCountBodySearchParamsFuzzyNameType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_headline_type_0 import (
            PeopleSearchCountBodySearchParamsHeadlineType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_industry_type_0 import (
            PeopleSearchCountBodySearchParamsIndustryType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_industry_v2_type_0 import (
            PeopleSearchCountBodySearchParamsIndustryV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_categories_type_0 import (
            PeopleSearchCountBodySearchParamsJobCategoriesType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_function_type_0 import (
            PeopleSearchCountBodySearchParamsJobFunctionType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_status_type_0 import (
            PeopleSearchCountBodySearchParamsJobStatusType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_status_type_1 import (
            PeopleSearchCountBodySearchParamsJobStatusType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_status_type_2 import (
            PeopleSearchCountBodySearchParamsJobStatusType2,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_title_v2_type_0 import (
            PeopleSearchCountBodySearchParamsJobTitleV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_title_v3_type_0 import (
            PeopleSearchCountBodySearchParamsJobTitleV3Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_jobs_type_0 import (
            PeopleSearchCountBodySearchParamsJobsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_joined_linked_in_at_type_0 import (
            PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_joined_linked_in_at_type_1 import (
            PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_keyword_search_options_type_0 import (
            PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_keywords_type_0 import (
            PeopleSearchCountBodySearchParamsKeywordsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_keywords_v2_type_0 import (
            PeopleSearchCountBodySearchParamsKeywordsV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_languages_type_0 import (
            PeopleSearchCountBodySearchParamsLanguagesType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_left_stealth_at_type_0 import (
            PeopleSearchCountBodySearchParamsLeftStealthAtType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_left_stealth_at_type_1 import (
            PeopleSearchCountBodySearchParamsLeftStealthAtType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_location_type_0 import (
            PeopleSearchCountBodySearchParamsLocationType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_num_connections_type_0 import (
            PeopleSearchCountBodySearchParamsNumConnectionsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_num_followers_type_0 import (
            PeopleSearchCountBodySearchParamsNumFollowersType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_past_job_text_type_0 import (
            PeopleSearchCountBodySearchParamsPastJobTextType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_past_jobs_type_0 import (
            PeopleSearchCountBodySearchParamsPastJobsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_publications_type_0 import (
            PeopleSearchCountBodySearchParamsPublicationsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_seniority_type_0 import (
            PeopleSearchCountBodySearchParamsSeniorityType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_started_at_company_type_0 import (
            PeopleSearchCountBodySearchParamsStartedAtCompanyType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_started_at_company_type_1 import (
            PeopleSearchCountBodySearchParamsStartedAtCompanyType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_started_in_role_type_0 import (
            PeopleSearchCountBodySearchParamsStartedInRoleType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_started_in_role_type_1 import (
            PeopleSearchCountBodySearchParamsStartedInRoleType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_state_type_0 import (
            PeopleSearchCountBodySearchParamsStateType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_stealth_v2_type_0 import (
            PeopleSearchCountBodySearchParamsStealthV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_stealth_v2_type_1 import (
            PeopleSearchCountBodySearchParamsStealthV2Type1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_tags_type_0 import (
            PeopleSearchCountBodySearchParamsTagsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_time_zone_type_0 import (
            PeopleSearchCountBodySearchParamsTimeZoneType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_unemployment_type_0 import (
            PeopleSearchCountBodySearchParamsUnemploymentType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_years_of_experience_type_0 import (
            PeopleSearchCountBodySearchParamsYearsOfExperienceType0,  # noqa: PLC0415
        )

        country_3_letter_code: dict[str, Any] | None | Unset
        if isinstance(self.country_3_letter_code, Unset):
            country_3_letter_code = UNSET
        elif isinstance(self.country_3_letter_code, PeopleSearchCountBodySearchParamsCountry3LetterCodeType0):
            country_3_letter_code = self.country_3_letter_code.to_dict()
        else:
            country_3_letter_code = self.country_3_letter_code

        num_connections: dict[str, Any] | None | Unset
        if isinstance(self.num_connections, Unset):
            num_connections = UNSET
        elif isinstance(self.num_connections, PeopleSearchCountBodySearchParamsNumConnectionsType0):
            num_connections = self.num_connections.to_dict()
        else:
            num_connections = self.num_connections

        num_followers: dict[str, Any] | None | Unset
        if isinstance(self.num_followers, Unset):
            num_followers = UNSET
        elif isinstance(self.num_followers, PeopleSearchCountBodySearchParamsNumFollowersType0):
            num_followers = self.num_followers.to_dict()
        else:
            num_followers = self.num_followers

        approx_age: dict[str, Any] | None | Unset
        if isinstance(self.approx_age, Unset):
            approx_age = UNSET
        elif isinstance(self.approx_age, PeopleSearchCountBodySearchParamsApproxAgeType0):
            approx_age = self.approx_age.to_dict()
        else:
            approx_age = self.approx_age

        keywords: dict[str, Any] | None | Unset
        if isinstance(self.keywords, Unset):
            keywords = UNSET
        elif isinstance(self.keywords, PeopleSearchCountBodySearchParamsKeywordsType0):
            keywords = self.keywords.to_dict()
        else:
            keywords = self.keywords

        keywords_v2: dict[str, Any] | None | Unset
        if isinstance(self.keywords_v2, Unset):
            keywords_v2 = UNSET
        elif isinstance(self.keywords_v2, PeopleSearchCountBodySearchParamsKeywordsV2Type0):
            keywords_v2 = self.keywords_v2.to_dict()
        else:
            keywords_v2 = self.keywords_v2

        keyword_search_options: dict[str, Any] | None | Unset
        if isinstance(self.keyword_search_options, Unset):
            keyword_search_options = UNSET
        elif isinstance(self.keyword_search_options, PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0):
            keyword_search_options = self.keyword_search_options.to_dict()
        else:
            keyword_search_options = self.keyword_search_options

        job_title_v2: dict[str, Any] | None | Unset
        if isinstance(self.job_title_v2, Unset):
            job_title_v2 = UNSET
        elif isinstance(self.job_title_v2, PeopleSearchCountBodySearchParamsJobTitleV2Type0):
            job_title_v2 = self.job_title_v2.to_dict()
        else:
            job_title_v2 = self.job_title_v2

        job_function: dict[str, Any] | None | Unset
        if isinstance(self.job_function, Unset):
            job_function = UNSET
        elif isinstance(self.job_function, PeopleSearchCountBodySearchParamsJobFunctionType0):
            job_function = self.job_function.to_dict()
        else:
            job_function = self.job_function

        exact_profile: dict[str, Any] | None | Unset
        if isinstance(self.exact_profile, Unset):
            exact_profile = UNSET
        elif isinstance(self.exact_profile, PeopleSearchCountBodySearchParamsExactProfileType0):
            exact_profile = self.exact_profile.to_dict()
        else:
            exact_profile = self.exact_profile

        exact_profile_v2: dict[str, Any] | None | Unset
        if isinstance(self.exact_profile_v2, Unset):
            exact_profile_v2 = UNSET
        elif isinstance(self.exact_profile_v2, PeopleSearchCountBodySearchParamsExactProfileV2Type0):
            exact_profile_v2 = self.exact_profile_v2.to_dict()
        else:
            exact_profile_v2 = self.exact_profile_v2

        started_in_role: dict[str, Any] | None | Unset
        if isinstance(self.started_in_role, Unset):
            started_in_role = UNSET
        elif isinstance(self.started_in_role, PeopleSearchCountBodySearchParamsStartedInRoleType0):
            started_in_role = self.started_in_role.to_dict()
        elif isinstance(self.started_in_role, PeopleSearchCountBodySearchParamsStartedInRoleType1):
            started_in_role = self.started_in_role.to_dict()
        else:
            started_in_role = self.started_in_role

        started_at_company: dict[str, Any] | None | Unset
        if isinstance(self.started_at_company, Unset):
            started_at_company = UNSET
        elif isinstance(self.started_at_company, PeopleSearchCountBodySearchParamsStartedAtCompanyType0):
            started_at_company = self.started_at_company.to_dict()
        elif isinstance(self.started_at_company, PeopleSearchCountBodySearchParamsStartedAtCompanyType1):
            started_at_company = self.started_at_company.to_dict()
        else:
            started_at_company = self.started_at_company

        location: dict[str, Any] | None | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        elif isinstance(self.location, PeopleSearchCountBodySearchParamsLocationType0):
            location = self.location.to_dict()
        else:
            location = self.location

        languages: dict[str, Any] | None | Unset
        if isinstance(self.languages, Unset):
            languages = UNSET
        elif isinstance(self.languages, PeopleSearchCountBodySearchParamsLanguagesType0):
            languages = self.languages.to_dict()
        else:
            languages = self.languages

        left_stealth_at: dict[str, Any] | None | Unset
        if isinstance(self.left_stealth_at, Unset):
            left_stealth_at = UNSET
        elif isinstance(self.left_stealth_at, PeopleSearchCountBodySearchParamsLeftStealthAtType0):
            left_stealth_at = self.left_stealth_at.to_dict()
        elif isinstance(self.left_stealth_at, PeopleSearchCountBodySearchParamsLeftStealthAtType1):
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
        elif isinstance(self.stealth_v2, PeopleSearchCountBodySearchParamsStealthV2Type0):
            stealth_v2 = self.stealth_v2.to_dict()
        elif isinstance(self.stealth_v2, PeopleSearchCountBodySearchParamsStealthV2Type1):
            stealth_v2 = self.stealth_v2.to_dict()
        else:
            stealth_v2 = self.stealth_v2

        education_v2: dict[str, Any] | None | Unset
        if isinstance(self.education_v2, Unset):
            education_v2 = UNSET
        elif isinstance(self.education_v2, PeopleSearchCountBodySearchParamsEducationV2Type0):
            education_v2 = self.education_v2.to_dict()
        else:
            education_v2 = self.education_v2

        job_status: dict[str, Any] | None | Unset
        if isinstance(self.job_status, Unset):
            job_status = UNSET
        elif isinstance(self.job_status, PeopleSearchCountBodySearchParamsJobStatusType0):
            job_status = self.job_status.to_dict()
        elif isinstance(self.job_status, PeopleSearchCountBodySearchParamsJobStatusType1):
            job_status = self.job_status.to_dict()
        elif isinstance(self.job_status, PeopleSearchCountBodySearchParamsJobStatusType2):
            job_status = self.job_status.to_dict()
        else:
            job_status = self.job_status

        time_zone: dict[str, Any] | None | Unset
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        elif isinstance(self.time_zone, PeopleSearchCountBodySearchParamsTimeZoneType0):
            time_zone = self.time_zone.to_dict()
        else:
            time_zone = self.time_zone

        past_job_text: dict[str, Any] | None | Unset
        if isinstance(self.past_job_text, Unset):
            past_job_text = UNSET
        elif isinstance(self.past_job_text, PeopleSearchCountBodySearchParamsPastJobTextType0):
            past_job_text = self.past_job_text.to_dict()
        else:
            past_job_text = self.past_job_text

        fuzzy_name: dict[str, Any] | None | Unset
        if isinstance(self.fuzzy_name, Unset):
            fuzzy_name = UNSET
        elif isinstance(self.fuzzy_name, PeopleSearchCountBodySearchParamsFuzzyNameType0):
            fuzzy_name = self.fuzzy_name.to_dict()
        else:
            fuzzy_name = self.fuzzy_name

        company_match_mode: dict[str, Any] | None | Unset
        if isinstance(self.company_match_mode, Unset):
            company_match_mode = UNSET
        elif isinstance(self.company_match_mode, PeopleSearchCountBodySearchParamsCompanyMatchModeType0):
            company_match_mode = self.company_match_mode.to_dict()
        elif isinstance(self.company_match_mode, PeopleSearchCountBodySearchParamsCompanyMatchModeType1):
            company_match_mode = self.company_match_mode.to_dict()
        else:
            company_match_mode = self.company_match_mode

        years_of_experience: dict[str, Any] | None | Unset
        if isinstance(self.years_of_experience, Unset):
            years_of_experience = UNSET
        elif isinstance(self.years_of_experience, PeopleSearchCountBodySearchParamsYearsOfExperienceType0):
            years_of_experience = self.years_of_experience.to_dict()
        else:
            years_of_experience = self.years_of_experience

        job_title_v3: dict[str, Any] | None | Unset
        if isinstance(self.job_title_v3, Unset):
            job_title_v3 = UNSET
        elif isinstance(self.job_title_v3, PeopleSearchCountBodySearchParamsJobTitleV3Type0):
            job_title_v3 = self.job_title_v3.to_dict()
        else:
            job_title_v3 = self.job_title_v3

        headline: dict[str, Any] | None | Unset
        if isinstance(self.headline, Unset):
            headline = UNSET
        elif isinstance(self.headline, PeopleSearchCountBodySearchParamsHeadlineType0):
            headline = self.headline.to_dict()
        else:
            headline = self.headline

        seniority: dict[str, Any] | None | Unset
        if isinstance(self.seniority, Unset):
            seniority = UNSET
        elif isinstance(self.seniority, PeopleSearchCountBodySearchParamsSeniorityType0):
            seniority = self.seniority.to_dict()
        else:
            seniority = self.seniority

        job_categories: dict[str, Any] | None | Unset
        if isinstance(self.job_categories, Unset):
            job_categories = UNSET
        elif isinstance(self.job_categories, PeopleSearchCountBodySearchParamsJobCategoriesType0):
            job_categories = self.job_categories.to_dict()
        else:
            job_categories = self.job_categories

        experience_industry: dict[str, Any] | None | Unset
        if isinstance(self.experience_industry, Unset):
            experience_industry = UNSET
        elif isinstance(self.experience_industry, PeopleSearchCountBodySearchParamsExperienceIndustryType0):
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
        elif isinstance(self.state, PeopleSearchCountBodySearchParamsStateType0):
            state = self.state.to_dict()
        else:
            state = self.state

        certifications: dict[str, Any] | None | Unset
        if isinstance(self.certifications, Unset):
            certifications = UNSET
        elif isinstance(self.certifications, PeopleSearchCountBodySearchParamsCertificationsType0):
            certifications = self.certifications.to_dict()
        else:
            certifications = self.certifications

        publications: dict[str, Any] | None | Unset
        if isinstance(self.publications, Unset):
            publications = UNSET
        elif isinstance(self.publications, PeopleSearchCountBodySearchParamsPublicationsType0):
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
        elif isinstance(self.employment_type, PeopleSearchCountBodySearchParamsEmploymentTypeType0):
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
        elif isinstance(self.industry, PeopleSearchCountBodySearchParamsIndustryType0):
            industry = self.industry.to_dict()
        else:
            industry = self.industry

        industry_v2: dict[str, Any] | None | Unset
        if isinstance(self.industry_v2, Unset):
            industry_v2 = UNSET
        elif isinstance(self.industry_v2, PeopleSearchCountBodySearchParamsIndustryV2Type0):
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
        elif isinstance(self.joined_linked_in_at, PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0):
            joined_linked_in_at = self.joined_linked_in_at.to_dict()
        elif isinstance(self.joined_linked_in_at, PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1):
            joined_linked_in_at = self.joined_linked_in_at.to_dict()
        else:
            joined_linked_in_at = self.joined_linked_in_at

        unemployment: dict[str, Any] | None | Unset
        if isinstance(self.unemployment, Unset):
            unemployment = UNSET
        elif isinstance(self.unemployment, PeopleSearchCountBodySearchParamsUnemploymentType0):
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
        elif isinstance(self.tags, PeopleSearchCountBodySearchParamsTagsType0):
            tags = self.tags.to_dict()
        else:
            tags = self.tags

        education: dict[str, Any] | None | Unset
        if isinstance(self.education, Unset):
            education = UNSET
        elif isinstance(self.education, PeopleSearchCountBodySearchParamsEducationType0):
            education = self.education.to_dict()
        else:
            education = self.education

        jobs: dict[str, Any] | None | Unset
        if isinstance(self.jobs, Unset):
            jobs = UNSET
        elif isinstance(self.jobs, PeopleSearchCountBodySearchParamsJobsType0):
            jobs = self.jobs.to_dict()
        else:
            jobs = self.jobs

        past_jobs: dict[str, Any] | None | Unset
        if isinstance(self.past_jobs, Unset):
            past_jobs = UNSET
        elif isinstance(self.past_jobs, PeopleSearchCountBodySearchParamsPastJobsType0):
            past_jobs = self.past_jobs.to_dict()
        else:
            past_jobs = self.past_jobs

        current_jobs: dict[str, Any] | None | Unset
        if isinstance(self.current_jobs, Unset):
            current_jobs = UNSET
        elif isinstance(self.current_jobs, PeopleSearchCountBodySearchParamsCurrentJobsType0):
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
        from ..models.people_search_count_body_search_params_approx_age_type_0 import (
            PeopleSearchCountBodySearchParamsApproxAgeType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_certifications_type_0 import (
            PeopleSearchCountBodySearchParamsCertificationsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_company_match_mode_type_0 import (
            PeopleSearchCountBodySearchParamsCompanyMatchModeType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_company_match_mode_type_1 import (
            PeopleSearchCountBodySearchParamsCompanyMatchModeType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_country_3_letter_code_type_0 import (
            PeopleSearchCountBodySearchParamsCountry3LetterCodeType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_current_jobs_type_0 import (
            PeopleSearchCountBodySearchParamsCurrentJobsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_education_type_0 import (
            PeopleSearchCountBodySearchParamsEducationType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_education_v2_type_0 import (
            PeopleSearchCountBodySearchParamsEducationV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_employment_type_type_0 import (
            PeopleSearchCountBodySearchParamsEmploymentTypeType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_exact_profile_type_0 import (
            PeopleSearchCountBodySearchParamsExactProfileType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_exact_profile_v2_type_0 import (
            PeopleSearchCountBodySearchParamsExactProfileV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_experience_industry_type_0 import (
            PeopleSearchCountBodySearchParamsExperienceIndustryType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_fuzzy_name_type_0 import (
            PeopleSearchCountBodySearchParamsFuzzyNameType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_headline_type_0 import (
            PeopleSearchCountBodySearchParamsHeadlineType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_industry_type_0 import (
            PeopleSearchCountBodySearchParamsIndustryType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_industry_v2_type_0 import (
            PeopleSearchCountBodySearchParamsIndustryV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_categories_type_0 import (
            PeopleSearchCountBodySearchParamsJobCategoriesType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_function_type_0 import (
            PeopleSearchCountBodySearchParamsJobFunctionType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_status_type_0 import (
            PeopleSearchCountBodySearchParamsJobStatusType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_status_type_1 import (
            PeopleSearchCountBodySearchParamsJobStatusType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_status_type_2 import (
            PeopleSearchCountBodySearchParamsJobStatusType2,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_title_v2_type_0 import (
            PeopleSearchCountBodySearchParamsJobTitleV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_job_title_v3_type_0 import (
            PeopleSearchCountBodySearchParamsJobTitleV3Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_jobs_type_0 import (
            PeopleSearchCountBodySearchParamsJobsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_joined_linked_in_at_type_0 import (
            PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_joined_linked_in_at_type_1 import (
            PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_keyword_search_options_type_0 import (
            PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_keywords_type_0 import (
            PeopleSearchCountBodySearchParamsKeywordsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_keywords_v2_type_0 import (
            PeopleSearchCountBodySearchParamsKeywordsV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_languages_type_0 import (
            PeopleSearchCountBodySearchParamsLanguagesType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_left_stealth_at_type_0 import (
            PeopleSearchCountBodySearchParamsLeftStealthAtType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_left_stealth_at_type_1 import (
            PeopleSearchCountBodySearchParamsLeftStealthAtType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_location_type_0 import (
            PeopleSearchCountBodySearchParamsLocationType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_num_connections_type_0 import (
            PeopleSearchCountBodySearchParamsNumConnectionsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_num_followers_type_0 import (
            PeopleSearchCountBodySearchParamsNumFollowersType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_past_job_text_type_0 import (
            PeopleSearchCountBodySearchParamsPastJobTextType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_past_jobs_type_0 import (
            PeopleSearchCountBodySearchParamsPastJobsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_publications_type_0 import (
            PeopleSearchCountBodySearchParamsPublicationsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_seniority_type_0 import (
            PeopleSearchCountBodySearchParamsSeniorityType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_sort_type_0_item import (
            PeopleSearchCountBodySearchParamsSortType0Item,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_started_at_company_type_0 import (
            PeopleSearchCountBodySearchParamsStartedAtCompanyType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_started_at_company_type_1 import (
            PeopleSearchCountBodySearchParamsStartedAtCompanyType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_started_in_role_type_0 import (
            PeopleSearchCountBodySearchParamsStartedInRoleType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_started_in_role_type_1 import (
            PeopleSearchCountBodySearchParamsStartedInRoleType1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_state_type_0 import (
            PeopleSearchCountBodySearchParamsStateType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_stealth_v2_type_0 import (
            PeopleSearchCountBodySearchParamsStealthV2Type0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_stealth_v2_type_1 import (
            PeopleSearchCountBodySearchParamsStealthV2Type1,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_tags_type_0 import (
            PeopleSearchCountBodySearchParamsTagsType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_time_zone_type_0 import (
            PeopleSearchCountBodySearchParamsTimeZoneType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_unemployment_type_0 import (
            PeopleSearchCountBodySearchParamsUnemploymentType0,  # noqa: PLC0415
        )
        from ..models.people_search_count_body_search_params_years_of_experience_type_0 import (
            PeopleSearchCountBodySearchParamsYearsOfExperienceType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_country_3_letter_code(
            data: object,
        ) -> None | PeopleSearchCountBodySearchParamsCountry3LetterCodeType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                country_3_letter_code_type_0 = PeopleSearchCountBodySearchParamsCountry3LetterCodeType0.from_dict(data)

                return country_3_letter_code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsCountry3LetterCodeType0 | Unset, data)

        country_3_letter_code = _parse_country_3_letter_code(d.pop("country3LetterCode", UNSET))

        def _parse_num_connections(data: object) -> None | PeopleSearchCountBodySearchParamsNumConnectionsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                num_connections_type_0 = PeopleSearchCountBodySearchParamsNumConnectionsType0.from_dict(data)

                return num_connections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsNumConnectionsType0 | Unset, data)

        num_connections = _parse_num_connections(d.pop("numConnections", UNSET))

        def _parse_num_followers(data: object) -> None | PeopleSearchCountBodySearchParamsNumFollowersType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                num_followers_type_0 = PeopleSearchCountBodySearchParamsNumFollowersType0.from_dict(data)

                return num_followers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsNumFollowersType0 | Unset, data)

        num_followers = _parse_num_followers(d.pop("numFollowers", UNSET))

        def _parse_approx_age(data: object) -> None | PeopleSearchCountBodySearchParamsApproxAgeType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                approx_age_type_0 = PeopleSearchCountBodySearchParamsApproxAgeType0.from_dict(data)

                return approx_age_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsApproxAgeType0 | Unset, data)

        approx_age = _parse_approx_age(d.pop("approxAge", UNSET))

        def _parse_keywords(data: object) -> None | PeopleSearchCountBodySearchParamsKeywordsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                keywords_type_0 = PeopleSearchCountBodySearchParamsKeywordsType0.from_dict(data)

                return keywords_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsKeywordsType0 | Unset, data)

        keywords = _parse_keywords(d.pop("keywords", UNSET))

        def _parse_keywords_v2(data: object) -> None | PeopleSearchCountBodySearchParamsKeywordsV2Type0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                keywords_v2_type_0 = PeopleSearchCountBodySearchParamsKeywordsV2Type0.from_dict(data)

                return keywords_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsKeywordsV2Type0 | Unset, data)

        keywords_v2 = _parse_keywords_v2(d.pop("keywordsV2", UNSET))

        def _parse_keyword_search_options(
            data: object,
        ) -> None | PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                keyword_search_options_type_0 = PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0.from_dict(
                    data
                )

                return keyword_search_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsKeywordSearchOptionsType0 | Unset, data)

        keyword_search_options = _parse_keyword_search_options(d.pop("keywordSearchOptions", UNSET))

        def _parse_job_title_v2(data: object) -> None | PeopleSearchCountBodySearchParamsJobTitleV2Type0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_title_v2_type_0 = PeopleSearchCountBodySearchParamsJobTitleV2Type0.from_dict(data)

                return job_title_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsJobTitleV2Type0 | Unset, data)

        job_title_v2 = _parse_job_title_v2(d.pop("jobTitleV2", UNSET))

        def _parse_job_function(data: object) -> None | PeopleSearchCountBodySearchParamsJobFunctionType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_function_type_0 = PeopleSearchCountBodySearchParamsJobFunctionType0.from_dict(data)

                return job_function_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsJobFunctionType0 | Unset, data)

        job_function = _parse_job_function(d.pop("jobFunction", UNSET))

        def _parse_exact_profile(data: object) -> None | PeopleSearchCountBodySearchParamsExactProfileType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                exact_profile_type_0 = PeopleSearchCountBodySearchParamsExactProfileType0.from_dict(data)

                return exact_profile_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsExactProfileType0 | Unset, data)

        exact_profile = _parse_exact_profile(d.pop("exactProfile", UNSET))

        def _parse_exact_profile_v2(
            data: object,
        ) -> None | PeopleSearchCountBodySearchParamsExactProfileV2Type0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                exact_profile_v2_type_0 = PeopleSearchCountBodySearchParamsExactProfileV2Type0.from_dict(data)

                return exact_profile_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsExactProfileV2Type0 | Unset, data)

        exact_profile_v2 = _parse_exact_profile_v2(d.pop("exactProfileV2", UNSET))

        def _parse_started_in_role(
            data: object,
        ) -> (
            None
            | PeopleSearchCountBodySearchParamsStartedInRoleType0
            | PeopleSearchCountBodySearchParamsStartedInRoleType1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                started_in_role_type_0 = PeopleSearchCountBodySearchParamsStartedInRoleType0.from_dict(data)

                return started_in_role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                started_in_role_type_1 = PeopleSearchCountBodySearchParamsStartedInRoleType1.from_dict(data)

                return started_in_role_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PeopleSearchCountBodySearchParamsStartedInRoleType0
                | PeopleSearchCountBodySearchParamsStartedInRoleType1
                | Unset,
                data,
            )

        started_in_role = _parse_started_in_role(d.pop("startedInRole", UNSET))

        def _parse_started_at_company(
            data: object,
        ) -> (
            None
            | PeopleSearchCountBodySearchParamsStartedAtCompanyType0
            | PeopleSearchCountBodySearchParamsStartedAtCompanyType1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                started_at_company_type_0 = PeopleSearchCountBodySearchParamsStartedAtCompanyType0.from_dict(data)

                return started_at_company_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                started_at_company_type_1 = PeopleSearchCountBodySearchParamsStartedAtCompanyType1.from_dict(data)

                return started_at_company_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PeopleSearchCountBodySearchParamsStartedAtCompanyType0
                | PeopleSearchCountBodySearchParamsStartedAtCompanyType1
                | Unset,
                data,
            )

        started_at_company = _parse_started_at_company(d.pop("startedAtCompany", UNSET))

        def _parse_location(data: object) -> None | PeopleSearchCountBodySearchParamsLocationType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_type_0 = PeopleSearchCountBodySearchParamsLocationType0.from_dict(data)

                return location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsLocationType0 | Unset, data)

        location = _parse_location(d.pop("location", UNSET))

        def _parse_languages(data: object) -> None | PeopleSearchCountBodySearchParamsLanguagesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                languages_type_0 = PeopleSearchCountBodySearchParamsLanguagesType0.from_dict(data)

                return languages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsLanguagesType0 | Unset, data)

        languages = _parse_languages(d.pop("languages", UNSET))

        def _parse_left_stealth_at(
            data: object,
        ) -> (
            None
            | PeopleSearchCountBodySearchParamsLeftStealthAtType0
            | PeopleSearchCountBodySearchParamsLeftStealthAtType1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                left_stealth_at_type_0 = PeopleSearchCountBodySearchParamsLeftStealthAtType0.from_dict(data)

                return left_stealth_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                left_stealth_at_type_1 = PeopleSearchCountBodySearchParamsLeftStealthAtType1.from_dict(data)

                return left_stealth_at_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PeopleSearchCountBodySearchParamsLeftStealthAtType0
                | PeopleSearchCountBodySearchParamsLeftStealthAtType1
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
            None
            | PeopleSearchCountBodySearchParamsStealthV2Type0
            | PeopleSearchCountBodySearchParamsStealthV2Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stealth_v2_type_0 = PeopleSearchCountBodySearchParamsStealthV2Type0.from_dict(data)

                return stealth_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stealth_v2_type_1 = PeopleSearchCountBodySearchParamsStealthV2Type1.from_dict(data)

                return stealth_v2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PeopleSearchCountBodySearchParamsStealthV2Type0
                | PeopleSearchCountBodySearchParamsStealthV2Type1
                | Unset,
                data,
            )

        stealth_v2 = _parse_stealth_v2(d.pop("stealthV2", UNSET))

        def _parse_education_v2(data: object) -> None | PeopleSearchCountBodySearchParamsEducationV2Type0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                education_v2_type_0 = PeopleSearchCountBodySearchParamsEducationV2Type0.from_dict(data)

                return education_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsEducationV2Type0 | Unset, data)

        education_v2 = _parse_education_v2(d.pop("educationV2", UNSET))

        def _parse_job_status(
            data: object,
        ) -> (
            None
            | PeopleSearchCountBodySearchParamsJobStatusType0
            | PeopleSearchCountBodySearchParamsJobStatusType1
            | PeopleSearchCountBodySearchParamsJobStatusType2
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_status_type_0 = PeopleSearchCountBodySearchParamsJobStatusType0.from_dict(data)

                return job_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_status_type_1 = PeopleSearchCountBodySearchParamsJobStatusType1.from_dict(data)

                return job_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_status_type_2 = PeopleSearchCountBodySearchParamsJobStatusType2.from_dict(data)

                return job_status_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PeopleSearchCountBodySearchParamsJobStatusType0
                | PeopleSearchCountBodySearchParamsJobStatusType1
                | PeopleSearchCountBodySearchParamsJobStatusType2
                | Unset,
                data,
            )

        job_status = _parse_job_status(d.pop("jobStatus", UNSET))

        def _parse_time_zone(data: object) -> None | PeopleSearchCountBodySearchParamsTimeZoneType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                time_zone_type_0 = PeopleSearchCountBodySearchParamsTimeZoneType0.from_dict(data)

                return time_zone_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsTimeZoneType0 | Unset, data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))

        def _parse_past_job_text(data: object) -> None | PeopleSearchCountBodySearchParamsPastJobTextType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                past_job_text_type_0 = PeopleSearchCountBodySearchParamsPastJobTextType0.from_dict(data)

                return past_job_text_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsPastJobTextType0 | Unset, data)

        past_job_text = _parse_past_job_text(d.pop("pastJobText", UNSET))

        def _parse_fuzzy_name(data: object) -> None | PeopleSearchCountBodySearchParamsFuzzyNameType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fuzzy_name_type_0 = PeopleSearchCountBodySearchParamsFuzzyNameType0.from_dict(data)

                return fuzzy_name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsFuzzyNameType0 | Unset, data)

        fuzzy_name = _parse_fuzzy_name(d.pop("fuzzyName", UNSET))

        def _parse_company_match_mode(
            data: object,
        ) -> (
            None
            | PeopleSearchCountBodySearchParamsCompanyMatchModeType0
            | PeopleSearchCountBodySearchParamsCompanyMatchModeType1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_match_mode_type_0 = PeopleSearchCountBodySearchParamsCompanyMatchModeType0.from_dict(data)

                return company_match_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_match_mode_type_1 = PeopleSearchCountBodySearchParamsCompanyMatchModeType1.from_dict(data)

                return company_match_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PeopleSearchCountBodySearchParamsCompanyMatchModeType0
                | PeopleSearchCountBodySearchParamsCompanyMatchModeType1
                | Unset,
                data,
            )

        company_match_mode = _parse_company_match_mode(d.pop("companyMatchMode", UNSET))

        def _parse_years_of_experience(
            data: object,
        ) -> None | PeopleSearchCountBodySearchParamsYearsOfExperienceType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                years_of_experience_type_0 = PeopleSearchCountBodySearchParamsYearsOfExperienceType0.from_dict(data)

                return years_of_experience_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsYearsOfExperienceType0 | Unset, data)

        years_of_experience = _parse_years_of_experience(d.pop("yearsOfExperience", UNSET))

        def _parse_job_title_v3(data: object) -> None | PeopleSearchCountBodySearchParamsJobTitleV3Type0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_title_v3_type_0 = PeopleSearchCountBodySearchParamsJobTitleV3Type0.from_dict(data)

                return job_title_v3_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsJobTitleV3Type0 | Unset, data)

        job_title_v3 = _parse_job_title_v3(d.pop("jobTitleV3", UNSET))

        def _parse_headline(data: object) -> None | PeopleSearchCountBodySearchParamsHeadlineType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                headline_type_0 = PeopleSearchCountBodySearchParamsHeadlineType0.from_dict(data)

                return headline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsHeadlineType0 | Unset, data)

        headline = _parse_headline(d.pop("headline", UNSET))

        def _parse_seniority(data: object) -> None | PeopleSearchCountBodySearchParamsSeniorityType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seniority_type_0 = PeopleSearchCountBodySearchParamsSeniorityType0.from_dict(data)

                return seniority_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsSeniorityType0 | Unset, data)

        seniority = _parse_seniority(d.pop("seniority", UNSET))

        def _parse_job_categories(data: object) -> None | PeopleSearchCountBodySearchParamsJobCategoriesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_categories_type_0 = PeopleSearchCountBodySearchParamsJobCategoriesType0.from_dict(data)

                return job_categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsJobCategoriesType0 | Unset, data)

        job_categories = _parse_job_categories(d.pop("jobCategories", UNSET))

        def _parse_experience_industry(
            data: object,
        ) -> None | PeopleSearchCountBodySearchParamsExperienceIndustryType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                experience_industry_type_0 = PeopleSearchCountBodySearchParamsExperienceIndustryType0.from_dict(data)

                return experience_industry_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsExperienceIndustryType0 | Unset, data)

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

        def _parse_state(data: object) -> None | PeopleSearchCountBodySearchParamsStateType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                state_type_0 = PeopleSearchCountBodySearchParamsStateType0.from_dict(data)

                return state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsStateType0 | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_certifications(data: object) -> None | PeopleSearchCountBodySearchParamsCertificationsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                certifications_type_0 = PeopleSearchCountBodySearchParamsCertificationsType0.from_dict(data)

                return certifications_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsCertificationsType0 | Unset, data)

        certifications = _parse_certifications(d.pop("certifications", UNSET))

        def _parse_publications(data: object) -> None | PeopleSearchCountBodySearchParamsPublicationsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                publications_type_0 = PeopleSearchCountBodySearchParamsPublicationsType0.from_dict(data)

                return publications_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsPublicationsType0 | Unset, data)

        publications = _parse_publications(d.pop("publications", UNSET))

        def _parse_has_no_education(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_no_education = _parse_has_no_education(d.pop("hasNoEducation", UNSET))

        def _parse_employment_type(data: object) -> None | PeopleSearchCountBodySearchParamsEmploymentTypeType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                employment_type_type_0 = PeopleSearchCountBodySearchParamsEmploymentTypeType0.from_dict(data)

                return employment_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsEmploymentTypeType0 | Unset, data)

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

        def _parse_industry(data: object) -> None | PeopleSearchCountBodySearchParamsIndustryType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                industry_type_0 = PeopleSearchCountBodySearchParamsIndustryType0.from_dict(data)

                return industry_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsIndustryType0 | Unset, data)

        industry = _parse_industry(d.pop("industry", UNSET))

        def _parse_industry_v2(data: object) -> None | PeopleSearchCountBodySearchParamsIndustryV2Type0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                industry_v2_type_0 = PeopleSearchCountBodySearchParamsIndustryV2Type0.from_dict(data)

                return industry_v2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsIndustryV2Type0 | Unset, data)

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
            None
            | PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0
            | PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                joined_linked_in_at_type_0 = PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0.from_dict(data)

                return joined_linked_in_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                joined_linked_in_at_type_1 = PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1.from_dict(data)

                return joined_linked_in_at_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PeopleSearchCountBodySearchParamsJoinedLinkedInAtType0
                | PeopleSearchCountBodySearchParamsJoinedLinkedInAtType1
                | Unset,
                data,
            )

        joined_linked_in_at = _parse_joined_linked_in_at(d.pop("joinedLinkedInAt", UNSET))

        def _parse_unemployment(data: object) -> None | PeopleSearchCountBodySearchParamsUnemploymentType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unemployment_type_0 = PeopleSearchCountBodySearchParamsUnemploymentType0.from_dict(data)

                return unemployment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsUnemploymentType0 | Unset, data)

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

        def _parse_tags(data: object) -> None | PeopleSearchCountBodySearchParamsTagsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tags_type_0 = PeopleSearchCountBodySearchParamsTagsType0.from_dict(data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsTagsType0 | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_education(data: object) -> None | PeopleSearchCountBodySearchParamsEducationType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                education_type_0 = PeopleSearchCountBodySearchParamsEducationType0.from_dict(data)

                return education_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsEducationType0 | Unset, data)

        education = _parse_education(d.pop("education", UNSET))

        def _parse_jobs(data: object) -> None | PeopleSearchCountBodySearchParamsJobsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                jobs_type_0 = PeopleSearchCountBodySearchParamsJobsType0.from_dict(data)

                return jobs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsJobsType0 | Unset, data)

        jobs = _parse_jobs(d.pop("jobs", UNSET))

        def _parse_past_jobs(data: object) -> None | PeopleSearchCountBodySearchParamsPastJobsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                past_jobs_type_0 = PeopleSearchCountBodySearchParamsPastJobsType0.from_dict(data)

                return past_jobs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsPastJobsType0 | Unset, data)

        past_jobs = _parse_past_jobs(d.pop("pastJobs", UNSET))

        def _parse_current_jobs(data: object) -> None | PeopleSearchCountBodySearchParamsCurrentJobsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_jobs_type_0 = PeopleSearchCountBodySearchParamsCurrentJobsType0.from_dict(data)

                return current_jobs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeopleSearchCountBodySearchParamsCurrentJobsType0 | Unset, data)

        current_jobs = _parse_current_jobs(d.pop("currentJobs", UNSET))

        def _parse_sort(data: object) -> list[PeopleSearchCountBodySearchParamsSortType0Item] | None | Unset:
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
                    sort_type_0_item = PeopleSearchCountBodySearchParamsSortType0Item.from_dict(sort_type_0_item_data)

                    sort_type_0.append(sort_type_0_item)

                return sort_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PeopleSearchCountBodySearchParamsSortType0Item] | None | Unset, data)

        sort = _parse_sort(d.pop("sort", UNSET))

        people_search_count_body_search_params = cls(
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

        return people_search_count_body_search_params
