from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_academic_qualification_type_0_item import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemAcademicQualificationType0Item,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_employment_type_type_0_item import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEmploymentTypeType0Item,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_end_date_precision_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_end_date_precision_type_2_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType2Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_end_date_precision_type_3_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType3Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_job_function_type_0_item import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionType0Item,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_job_function_v2_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_job_function_v2_type_2_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type2Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_job_function_v2_type_3_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type3Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_job_specialty_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_job_specialty_type_2_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType2Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_job_specialty_type_3_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType3Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_modality_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_modality_type_2_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType2Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_modality_type_3_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType3Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_seniority_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_seniority_type_2_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType2Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_seniority_type_3_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType3Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_start_date_precision_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_start_date_precision_type_2_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType2Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_start_date_precision_type_3_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType3Type1,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_company_details_type_0 import (
        PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemCompanyDetailsType0,
    )


T = TypeVar(
    "T", bound="PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0Item"
)


@_attrs_define
class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0Item:
    """
    Attributes:
        company_details (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExper
            iencesType0ItemCompanyDetailsType0 | Unset):
        linkedin_company_id (None | str | Unset):
        is_current (bool | None | Unset):
        company_name (None | str | Unset):
        locality (None | str | Unset):
        start_date (None | str | Unset):
        end_date (None | str | Unset):
        start_date_precision (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWork
            ExperiencesType0ItemStartDatePrecisionType1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfile
            Type0DetailedWorkExperiencesType0ItemStartDatePrecisionType2Type1 | PollBulkReverseEmailLookupResponse200OutputR
            esultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType3Type1 | Unset):
        end_date_precision (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkEx
            periencesType0ItemEndDatePrecisionType1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType
            0DetailedWorkExperiencesType0ItemEndDatePrecisionType2Type1 | PollBulkReverseEmailLookupResponse200OutputResults
            Type0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType3Type1 | Unset):
        summary (None | str | Unset):
        title (None | str | Unset):
        seniority (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiences
            Type0ItemSeniorityType1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExp
            eriencesType0ItemSeniorityType2Type1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0De
            tailedWorkExperiencesType0ItemSeniorityType3Type1 | Unset):
        job_function (list[PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperience
            sType0ItemJobFunctionType0Item] | None | Unset):
        job_function_v2 (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExper
            iencesType0ItemJobFunctionV2Type1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0Detai
            ledWorkExperiencesType0ItemJobFunctionV2Type2Type1 | PollBulkReverseEmailLookupResponse200OutputResultsType0Item
            ProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type3Type1 | Unset):
        job_specialty (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperie
            ncesType0ItemJobSpecialtyType1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0Detailed
            WorkExperiencesType0ItemJobSpecialtyType2Type1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProf
            ileType0DetailedWorkExperiencesType0ItemJobSpecialtyType3Type1 | Unset):
        employment_type (list[PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperie
            ncesType0ItemEmploymentTypeType0Item] | None | Unset):
        academic_qualification (list[PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWork
            ExperiencesType0ItemAcademicQualificationType0Item] | None | Unset):
        company_start_date (None | str | Unset):
        company_end_date (None | str | Unset):
        company_org_id (None | str | Unset):
        company_linkedin_ids (list[str] | None | Unset):
        industry (None | str | Unset):
        cleaned_title (None | str | Unset):
        company_logo_url (None | str | Unset):
        company_linkedin_url (None | str | Unset):
        company_linkedin_slug (None | str | Unset):
        modality (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesT
            ype0ItemModalityType1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExper
            iencesType0ItemModalityType2Type1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0Detai
            ledWorkExperiencesType0ItemModalityType3Type1 | Unset):
    """

    company_details: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemCompanyDetailsType0
        | Unset
    ) = UNSET
    linkedin_company_id: None | str | Unset = UNSET
    is_current: bool | None | Unset = UNSET
    company_name: None | str | Unset = UNSET
    locality: None | str | Unset = UNSET
    start_date: None | str | Unset = UNSET
    end_date: None | str | Unset = UNSET
    start_date_precision: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType2Type1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType3Type1
        | Unset
    ) = UNSET
    end_date_precision: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType2Type1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType3Type1
        | Unset
    ) = UNSET
    summary: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    seniority: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType2Type1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType3Type1
        | Unset
    ) = UNSET
    job_function: (
        list[
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionType0Item
        ]
        | None
        | Unset
    ) = UNSET
    job_function_v2: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type2Type1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type3Type1
        | Unset
    ) = UNSET
    job_specialty: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType2Type1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType3Type1
        | Unset
    ) = UNSET
    employment_type: (
        list[
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEmploymentTypeType0Item
        ]
        | None
        | Unset
    ) = UNSET
    academic_qualification: (
        list[
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemAcademicQualificationType0Item
        ]
        | None
        | Unset
    ) = UNSET
    company_start_date: None | str | Unset = UNSET
    company_end_date: None | str | Unset = UNSET
    company_org_id: None | str | Unset = UNSET
    company_linkedin_ids: list[str] | None | Unset = UNSET
    industry: None | str | Unset = UNSET
    cleaned_title: None | str | Unset = UNSET
    company_logo_url: None | str | Unset = UNSET
    company_linkedin_url: None | str | Unset = UNSET
    company_linkedin_slug: None | str | Unset = UNSET
    modality: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType2Type1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType3Type1
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_company_details_type_0 import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemCompanyDetailsType0,  # noqa: PLC0415
        )

        company_details: dict[str, Any] | None | Unset
        if isinstance(self.company_details, Unset):
            company_details = UNSET
        elif isinstance(
            self.company_details,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemCompanyDetailsType0,
        ):
            company_details = self.company_details.to_dict()
        else:
            company_details = self.company_details

        linkedin_company_id: None | str | Unset
        if isinstance(self.linkedin_company_id, Unset):
            linkedin_company_id = UNSET
        else:
            linkedin_company_id = self.linkedin_company_id

        is_current: bool | None | Unset
        if isinstance(self.is_current, Unset):
            is_current = UNSET
        else:
            is_current = self.is_current

        company_name: None | str | Unset
        if isinstance(self.company_name, Unset):
            company_name = UNSET
        else:
            company_name = self.company_name

        locality: None | str | Unset
        if isinstance(self.locality, Unset):
            locality = UNSET
        else:
            locality = self.locality

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        else:
            end_date = self.end_date

        start_date_precision: None | str | Unset
        if isinstance(self.start_date_precision, Unset):
            start_date_precision = UNSET
        elif isinstance(
            self.start_date_precision,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType1,
        ):
            start_date_precision = self.start_date_precision.value
        elif isinstance(
            self.start_date_precision,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType2Type1,
        ):
            start_date_precision = self.start_date_precision.value
        elif isinstance(
            self.start_date_precision,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType3Type1,
        ):
            start_date_precision = self.start_date_precision.value
        else:
            start_date_precision = self.start_date_precision

        end_date_precision: None | str | Unset
        if isinstance(self.end_date_precision, Unset):
            end_date_precision = UNSET
        elif isinstance(
            self.end_date_precision,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType1,
        ):
            end_date_precision = self.end_date_precision.value
        elif isinstance(
            self.end_date_precision,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType2Type1,
        ):
            end_date_precision = self.end_date_precision.value
        elif isinstance(
            self.end_date_precision,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType3Type1,
        ):
            end_date_precision = self.end_date_precision.value
        else:
            end_date_precision = self.end_date_precision

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        seniority: None | str | Unset
        if isinstance(self.seniority, Unset):
            seniority = UNSET
        elif isinstance(
            self.seniority,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType1,
        ):
            seniority = self.seniority.value
        elif isinstance(
            self.seniority,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType2Type1,
        ):
            seniority = self.seniority.value
        elif isinstance(
            self.seniority,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType3Type1,
        ):
            seniority = self.seniority.value
        else:
            seniority = self.seniority

        job_function: list[str] | None | Unset
        if isinstance(self.job_function, Unset):
            job_function = UNSET
        elif isinstance(self.job_function, list):
            job_function = []
            for job_function_type_0_item_data in self.job_function:
                job_function_type_0_item = job_function_type_0_item_data.value
                job_function.append(job_function_type_0_item)

        else:
            job_function = self.job_function

        job_function_v2: None | str | Unset
        if isinstance(self.job_function_v2, Unset):
            job_function_v2 = UNSET
        elif isinstance(
            self.job_function_v2,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type1,
        ):
            job_function_v2 = self.job_function_v2.value
        elif isinstance(
            self.job_function_v2,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type2Type1,
        ):
            job_function_v2 = self.job_function_v2.value
        elif isinstance(
            self.job_function_v2,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type3Type1,
        ):
            job_function_v2 = self.job_function_v2.value
        else:
            job_function_v2 = self.job_function_v2

        job_specialty: None | str | Unset
        if isinstance(self.job_specialty, Unset):
            job_specialty = UNSET
        elif isinstance(
            self.job_specialty,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType1,
        ):
            job_specialty = self.job_specialty.value
        elif isinstance(
            self.job_specialty,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType2Type1,
        ):
            job_specialty = self.job_specialty.value
        elif isinstance(
            self.job_specialty,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType3Type1,
        ):
            job_specialty = self.job_specialty.value
        else:
            job_specialty = self.job_specialty

        employment_type: list[str] | None | Unset
        if isinstance(self.employment_type, Unset):
            employment_type = UNSET
        elif isinstance(self.employment_type, list):
            employment_type = []
            for employment_type_type_0_item_data in self.employment_type:
                employment_type_type_0_item = employment_type_type_0_item_data.value
                employment_type.append(employment_type_type_0_item)

        else:
            employment_type = self.employment_type

        academic_qualification: list[str] | None | Unset
        if isinstance(self.academic_qualification, Unset):
            academic_qualification = UNSET
        elif isinstance(self.academic_qualification, list):
            academic_qualification = []
            for academic_qualification_type_0_item_data in self.academic_qualification:
                academic_qualification_type_0_item = academic_qualification_type_0_item_data.value
                academic_qualification.append(academic_qualification_type_0_item)

        else:
            academic_qualification = self.academic_qualification

        company_start_date: None | str | Unset
        if isinstance(self.company_start_date, Unset):
            company_start_date = UNSET
        else:
            company_start_date = self.company_start_date

        company_end_date: None | str | Unset
        if isinstance(self.company_end_date, Unset):
            company_end_date = UNSET
        else:
            company_end_date = self.company_end_date

        company_org_id: None | str | Unset
        if isinstance(self.company_org_id, Unset):
            company_org_id = UNSET
        else:
            company_org_id = self.company_org_id

        company_linkedin_ids: list[str] | None | Unset
        if isinstance(self.company_linkedin_ids, Unset):
            company_linkedin_ids = UNSET
        elif isinstance(self.company_linkedin_ids, list):
            company_linkedin_ids = self.company_linkedin_ids

        else:
            company_linkedin_ids = self.company_linkedin_ids

        industry: None | str | Unset
        if isinstance(self.industry, Unset):
            industry = UNSET
        else:
            industry = self.industry

        cleaned_title: None | str | Unset
        if isinstance(self.cleaned_title, Unset):
            cleaned_title = UNSET
        else:
            cleaned_title = self.cleaned_title

        company_logo_url: None | str | Unset
        if isinstance(self.company_logo_url, Unset):
            company_logo_url = UNSET
        else:
            company_logo_url = self.company_logo_url

        company_linkedin_url: None | str | Unset
        if isinstance(self.company_linkedin_url, Unset):
            company_linkedin_url = UNSET
        else:
            company_linkedin_url = self.company_linkedin_url

        company_linkedin_slug: None | str | Unset
        if isinstance(self.company_linkedin_slug, Unset):
            company_linkedin_slug = UNSET
        else:
            company_linkedin_slug = self.company_linkedin_slug

        modality: None | str | Unset
        if isinstance(self.modality, Unset):
            modality = UNSET
        elif isinstance(
            self.modality,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType1,
        ):
            modality = self.modality.value
        elif isinstance(
            self.modality,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType2Type1,
        ):
            modality = self.modality.value
        elif isinstance(
            self.modality,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType3Type1,
        ):
            modality = self.modality.value
        else:
            modality = self.modality

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if company_details is not UNSET:
            field_dict["company_details"] = company_details
        if linkedin_company_id is not UNSET:
            field_dict["linkedin_company_id"] = linkedin_company_id
        if is_current is not UNSET:
            field_dict["is_current"] = is_current
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if locality is not UNSET:
            field_dict["locality"] = locality
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if start_date_precision is not UNSET:
            field_dict["start_date_precision"] = start_date_precision
        if end_date_precision is not UNSET:
            field_dict["end_date_precision"] = end_date_precision
        if summary is not UNSET:
            field_dict["summary"] = summary
        if title is not UNSET:
            field_dict["title"] = title
        if seniority is not UNSET:
            field_dict["seniority"] = seniority
        if job_function is not UNSET:
            field_dict["job_function"] = job_function
        if job_function_v2 is not UNSET:
            field_dict["job_function_v2"] = job_function_v2
        if job_specialty is not UNSET:
            field_dict["job_specialty"] = job_specialty
        if employment_type is not UNSET:
            field_dict["employment_type"] = employment_type
        if academic_qualification is not UNSET:
            field_dict["academic_qualification"] = academic_qualification
        if company_start_date is not UNSET:
            field_dict["company_start_date"] = company_start_date
        if company_end_date is not UNSET:
            field_dict["company_end_date"] = company_end_date
        if company_org_id is not UNSET:
            field_dict["company_org_id"] = company_org_id
        if company_linkedin_ids is not UNSET:
            field_dict["company_linkedin_ids"] = company_linkedin_ids
        if industry is not UNSET:
            field_dict["industry"] = industry
        if cleaned_title is not UNSET:
            field_dict["cleaned_title"] = cleaned_title
        if company_logo_url is not UNSET:
            field_dict["company_logo_url"] = company_logo_url
        if company_linkedin_url is not UNSET:
            field_dict["company_linkedin_url"] = company_linkedin_url
        if company_linkedin_slug is not UNSET:
            field_dict["company_linkedin_slug"] = company_linkedin_slug
        if modality is not UNSET:
            field_dict["modality"] = modality

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item_company_details_type_0 import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemCompanyDetailsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_company_details(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemCompanyDetailsType0
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_details_type_0 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemCompanyDetailsType0.from_dict(
                    data
                )

                return company_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemCompanyDetailsType0
                | Unset,
                data,
            )

        company_details = _parse_company_details(d.pop("company_details", UNSET))

        def _parse_linkedin_company_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin_company_id = _parse_linkedin_company_id(d.pop("linkedin_company_id", UNSET))

        def _parse_is_current(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_current = _parse_is_current(d.pop("is_current", UNSET))

        def _parse_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_name = _parse_company_name(d.pop("company_name", UNSET))

        def _parse_locality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locality = _parse_locality(d.pop("locality", UNSET))

        def _parse_start_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_date = _parse_start_date(d.pop("start_date", UNSET))

        def _parse_end_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_date = _parse_end_date(d.pop("end_date", UNSET))

        def _parse_start_date_precision(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType2Type1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_precision_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType1(
                    data
                )

                return start_date_precision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_precision_type_2_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType2Type1(
                    data
                )

                return start_date_precision_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_precision_type_3_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType3Type1(
                    data
                )

                return start_date_precision_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType2Type1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType3Type1
                | Unset,
                data,
            )

        start_date_precision = _parse_start_date_precision(d.pop("start_date_precision", UNSET))

        def _parse_end_date_precision(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType2Type1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_precision_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType1(
                    data
                )

                return end_date_precision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_precision_type_2_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType2Type1(
                    data
                )

                return end_date_precision_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_precision_type_3_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType3Type1(
                    data
                )

                return end_date_precision_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType2Type1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEndDatePrecisionType3Type1
                | Unset,
                data,
            )

        end_date_precision = _parse_end_date_precision(d.pop("end_date_precision", UNSET))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_seniority(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType2Type1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                seniority_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType1(
                    data
                )

                return seniority_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                seniority_type_2_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType2Type1(
                    data
                )

                return seniority_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                seniority_type_3_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType3Type1(
                    data
                )

                return seniority_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType2Type1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemSeniorityType3Type1
                | Unset,
                data,
            )

        seniority = _parse_seniority(d.pop("seniority", UNSET))

        def _parse_job_function(
            data: object,
        ) -> (
            list[
                PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionType0Item
            ]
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
                job_function_type_0 = []
                _job_function_type_0 = data
                for job_function_type_0_item_data in _job_function_type_0:
                    job_function_type_0_item = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionType0Item(
                        job_function_type_0_item_data
                    )

                    job_function_type_0.append(job_function_type_0_item)

                return job_function_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
                    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionType0Item
                ]
                | None
                | Unset,
                data,
            )

        job_function = _parse_job_function(d.pop("job_function", UNSET))

        def _parse_job_function_v2(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type2Type1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_function_v2_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type1(
                    data
                )

                return job_function_v2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_function_v2_type_2_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type2Type1(
                    data
                )

                return job_function_v2_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_function_v2_type_3_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type3Type1(
                    data
                )

                return job_function_v2_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type2Type1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobFunctionV2Type3Type1
                | Unset,
                data,
            )

        job_function_v2 = _parse_job_function_v2(d.pop("job_function_v2", UNSET))

        def _parse_job_specialty(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType2Type1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_specialty_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType1(
                    data
                )

                return job_specialty_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_specialty_type_2_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType2Type1(
                    data
                )

                return job_specialty_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_specialty_type_3_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType3Type1(
                    data
                )

                return job_specialty_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType2Type1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemJobSpecialtyType3Type1
                | Unset,
                data,
            )

        job_specialty = _parse_job_specialty(d.pop("job_specialty", UNSET))

        def _parse_employment_type(
            data: object,
        ) -> (
            list[
                PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEmploymentTypeType0Item
            ]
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
                employment_type_type_0 = []
                _employment_type_type_0 = data
                for employment_type_type_0_item_data in _employment_type_type_0:
                    employment_type_type_0_item = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEmploymentTypeType0Item(
                        employment_type_type_0_item_data
                    )

                    employment_type_type_0.append(employment_type_type_0_item)

                return employment_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
                    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEmploymentTypeType0Item
                ]
                | None
                | Unset,
                data,
            )

        employment_type = _parse_employment_type(d.pop("employment_type", UNSET))

        def _parse_academic_qualification(
            data: object,
        ) -> (
            list[
                PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemAcademicQualificationType0Item
            ]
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
                academic_qualification_type_0 = []
                _academic_qualification_type_0 = data
                for academic_qualification_type_0_item_data in _academic_qualification_type_0:
                    academic_qualification_type_0_item = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemAcademicQualificationType0Item(
                        academic_qualification_type_0_item_data
                    )

                    academic_qualification_type_0.append(academic_qualification_type_0_item)

                return academic_qualification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
                    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemAcademicQualificationType0Item
                ]
                | None
                | Unset,
                data,
            )

        academic_qualification = _parse_academic_qualification(d.pop("academic_qualification", UNSET))

        def _parse_company_start_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_start_date = _parse_company_start_date(d.pop("company_start_date", UNSET))

        def _parse_company_end_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_end_date = _parse_company_end_date(d.pop("company_end_date", UNSET))

        def _parse_company_org_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_org_id = _parse_company_org_id(d.pop("company_org_id", UNSET))

        def _parse_company_linkedin_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                company_linkedin_ids_type_0 = cast(list[str], data)

                return company_linkedin_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        company_linkedin_ids = _parse_company_linkedin_ids(d.pop("company_linkedin_ids", UNSET))

        def _parse_industry(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        industry = _parse_industry(d.pop("industry", UNSET))

        def _parse_cleaned_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cleaned_title = _parse_cleaned_title(d.pop("cleaned_title", UNSET))

        def _parse_company_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_logo_url = _parse_company_logo_url(d.pop("company_logo_url", UNSET))

        def _parse_company_linkedin_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_linkedin_url = _parse_company_linkedin_url(d.pop("company_linkedin_url", UNSET))

        def _parse_company_linkedin_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_linkedin_slug = _parse_company_linkedin_slug(d.pop("company_linkedin_slug", UNSET))

        def _parse_modality(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType2Type1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modality_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType1(
                    data
                )

                return modality_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modality_type_2_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType2Type1(
                    data
                )

                return modality_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modality_type_3_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType3Type1(
                    data
                )

                return modality_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType2Type1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemModalityType3Type1
                | Unset,
                data,
            )

        modality = _parse_modality(d.pop("modality", UNSET))

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item = cls(
            company_details=company_details,
            linkedin_company_id=linkedin_company_id,
            is_current=is_current,
            company_name=company_name,
            locality=locality,
            start_date=start_date,
            end_date=end_date,
            start_date_precision=start_date_precision,
            end_date_precision=end_date_precision,
            summary=summary,
            title=title,
            seniority=seniority,
            job_function=job_function,
            job_function_v2=job_function_v2,
            job_specialty=job_specialty,
            employment_type=employment_type,
            academic_qualification=academic_qualification,
            company_start_date=company_start_date,
            company_end_date=company_end_date,
            company_org_id=company_org_id,
            company_linkedin_ids=company_linkedin_ids,
            industry=industry,
            cleaned_title=cleaned_title,
            company_logo_url=company_logo_url,
            company_linkedin_url=company_linkedin_url,
            company_linkedin_slug=company_linkedin_slug,
            modality=modality,
        )

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_work_experiences_type_0_item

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
