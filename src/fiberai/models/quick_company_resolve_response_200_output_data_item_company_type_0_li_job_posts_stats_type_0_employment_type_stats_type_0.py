from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_apprenticeship import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Apprenticeship,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_contract import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Contract,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_freelance import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Freelance,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_full_time import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0FullTime,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_internship import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Internship,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_other import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Other,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_part_time import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0PartTime,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_seasonal import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Seasonal,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_self_employed import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0SelfEmployed,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_temporary import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Temporary,
    )
    from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_volunteer import (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Volunteer,
    )


T = TypeVar(
    "T", bound="QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0"
)


@_attrs_define
class QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0:
    """
    Attributes:
        full_time
            (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0FullTime |
            Unset):
        temporary
            (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Temporary |
            Unset):
        internship
            (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Internship
            | Unset):
        contract
            (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Contract |
            Unset):
        part_time
            (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0PartTime |
            Unset):
        volunteer
            (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Volunteer |
            Unset):
        other (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Other
            | Unset):
        self_employed (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsTy
            pe0SelfEmployed | Unset):
        freelance
            (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Freelance |
            Unset):
        apprenticeship (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsT
            ype0Apprenticeship | Unset):
        seasonal
            (QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Seasonal |
            Unset):
    """

    full_time: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0FullTime
        | Unset
    ) = UNSET
    temporary: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Temporary
        | Unset
    ) = UNSET
    internship: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Internship
        | Unset
    ) = UNSET
    contract: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Contract
        | Unset
    ) = UNSET
    part_time: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0PartTime
        | Unset
    ) = UNSET
    volunteer: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Volunteer
        | Unset
    ) = UNSET
    other: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Other
        | Unset
    ) = UNSET
    self_employed: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0SelfEmployed
        | Unset
    ) = UNSET
    freelance: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Freelance
        | Unset
    ) = UNSET
    apprenticeship: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Apprenticeship
        | Unset
    ) = UNSET
    seasonal: (
        QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Seasonal
        | Unset
    ) = UNSET

    def to_dict(self) -> dict[str, Any]:
        full_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.full_time, Unset):
            full_time = self.full_time.to_dict()

        temporary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.temporary, Unset):
            temporary = self.temporary.to_dict()

        internship: dict[str, Any] | Unset = UNSET
        if not isinstance(self.internship, Unset):
            internship = self.internship.to_dict()

        contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.contract, Unset):
            contract = self.contract.to_dict()

        part_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.part_time, Unset):
            part_time = self.part_time.to_dict()

        volunteer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volunteer, Unset):
            volunteer = self.volunteer.to_dict()

        other: dict[str, Any] | Unset = UNSET
        if not isinstance(self.other, Unset):
            other = self.other.to_dict()

        self_employed: dict[str, Any] | Unset = UNSET
        if not isinstance(self.self_employed, Unset):
            self_employed = self.self_employed.to_dict()

        freelance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.freelance, Unset):
            freelance = self.freelance.to_dict()

        apprenticeship: dict[str, Any] | Unset = UNSET
        if not isinstance(self.apprenticeship, Unset):
            apprenticeship = self.apprenticeship.to_dict()

        seasonal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seasonal, Unset):
            seasonal = self.seasonal.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if full_time is not UNSET:
            field_dict["Full-time"] = full_time
        if temporary is not UNSET:
            field_dict["Temporary"] = temporary
        if internship is not UNSET:
            field_dict["Internship"] = internship
        if contract is not UNSET:
            field_dict["Contract"] = contract
        if part_time is not UNSET:
            field_dict["Part-time"] = part_time
        if volunteer is not UNSET:
            field_dict["Volunteer"] = volunteer
        if other is not UNSET:
            field_dict["Other"] = other
        if self_employed is not UNSET:
            field_dict["Self-employed"] = self_employed
        if freelance is not UNSET:
            field_dict["Freelance"] = freelance
        if apprenticeship is not UNSET:
            field_dict["Apprenticeship"] = apprenticeship
        if seasonal is not UNSET:
            field_dict["Seasonal"] = seasonal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_apprenticeship import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Apprenticeship,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_contract import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Contract,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_freelance import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Freelance,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_full_time import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0FullTime,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_internship import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Internship,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_other import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Other,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_part_time import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0PartTime,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_seasonal import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Seasonal,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_self_employed import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0SelfEmployed,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_temporary import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Temporary,  # noqa: PLC0415
        )
        from ..models.quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0_volunteer import (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Volunteer,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _full_time = d.pop("Full-time", UNSET)
        full_time: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0FullTime
            | Unset
        )
        if isinstance(_full_time, Unset):
            full_time = UNSET
        else:
            full_time = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0FullTime.from_dict(
                _full_time
            )

        _temporary = d.pop("Temporary", UNSET)
        temporary: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Temporary
            | Unset
        )
        if isinstance(_temporary, Unset):
            temporary = UNSET
        else:
            temporary = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Temporary.from_dict(
                _temporary
            )

        _internship = d.pop("Internship", UNSET)
        internship: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Internship
            | Unset
        )
        if isinstance(_internship, Unset):
            internship = UNSET
        else:
            internship = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Internship.from_dict(
                _internship
            )

        _contract = d.pop("Contract", UNSET)
        contract: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Contract
            | Unset
        )
        if isinstance(_contract, Unset):
            contract = UNSET
        else:
            contract = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Contract.from_dict(
                _contract
            )

        _part_time = d.pop("Part-time", UNSET)
        part_time: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0PartTime
            | Unset
        )
        if isinstance(_part_time, Unset):
            part_time = UNSET
        else:
            part_time = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0PartTime.from_dict(
                _part_time
            )

        _volunteer = d.pop("Volunteer", UNSET)
        volunteer: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Volunteer
            | Unset
        )
        if isinstance(_volunteer, Unset):
            volunteer = UNSET
        else:
            volunteer = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Volunteer.from_dict(
                _volunteer
            )

        _other = d.pop("Other", UNSET)
        other: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Other
            | Unset
        )
        if isinstance(_other, Unset):
            other = UNSET
        else:
            other = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Other.from_dict(
                _other
            )

        _self_employed = d.pop("Self-employed", UNSET)
        self_employed: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0SelfEmployed
            | Unset
        )
        if isinstance(_self_employed, Unset):
            self_employed = UNSET
        else:
            self_employed = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0SelfEmployed.from_dict(
                _self_employed
            )

        _freelance = d.pop("Freelance", UNSET)
        freelance: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Freelance
            | Unset
        )
        if isinstance(_freelance, Unset):
            freelance = UNSET
        else:
            freelance = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Freelance.from_dict(
                _freelance
            )

        _apprenticeship = d.pop("Apprenticeship", UNSET)
        apprenticeship: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Apprenticeship
            | Unset
        )
        if isinstance(_apprenticeship, Unset):
            apprenticeship = UNSET
        else:
            apprenticeship = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Apprenticeship.from_dict(
                _apprenticeship
            )

        _seasonal = d.pop("Seasonal", UNSET)
        seasonal: (
            QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Seasonal
            | Unset
        )
        if isinstance(_seasonal, Unset):
            seasonal = UNSET
        else:
            seasonal = QuickCompanyResolveResponse200OutputDataItemCompanyType0LiJobPostsStatsType0EmploymentTypeStatsType0Seasonal.from_dict(
                _seasonal
            )

        quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0 = cls(
            full_time=full_time,
            temporary=temporary,
            internship=internship,
            contract=contract,
            part_time=part_time,
            volunteer=volunteer,
            other=other,
            self_employed=self_employed,
            freelance=freelance,
            apprenticeship=apprenticeship,
            seasonal=seasonal,
        )

        return quick_company_resolve_response_200_output_data_item_company_type_0_li_job_posts_stats_type_0_employment_type_stats_type_0
