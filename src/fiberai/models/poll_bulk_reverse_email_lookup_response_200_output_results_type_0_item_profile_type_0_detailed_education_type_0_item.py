from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item_degree_level_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item_degree_level_type_2_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType2Type1,
)
from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item_degree_level_type_3_type_1 import (
    PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType3Type1,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item_school_details_type_0 import (
        PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemSchoolDetailsType0,
    )


T = TypeVar(
    "T", bound="PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0Item"
)


@_attrs_define
class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0Item:
    """
    Attributes:
        school_details (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationT
            ype0ItemSchoolDetailsType0 | Unset):
        school_id (None | str | Unset):
        school_name (None | str | Unset):
        field_of_study_id (None | str | Unset):
        field_of_study_name (None | str | Unset):
        degree (None | str | Unset):
        degree_level (None | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationTyp
            e0ItemDegreeLevelType1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducatio
            nType0ItemDegreeLevelType2Type1 | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0Detaile
            dEducationType0ItemDegreeLevelType3Type1 | Unset):
        grade (None | str | Unset):
        start_date (None | str | Unset):
        end_date (None | str | Unset):
        activities (None | str | Unset):
        notes (None | str | Unset):
        school_logo_url (None | str | Unset):
        school_linkedin_url (None | str | Unset):
    """

    school_details: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemSchoolDetailsType0
        | Unset
    ) = UNSET
    school_id: None | str | Unset = UNSET
    school_name: None | str | Unset = UNSET
    field_of_study_id: None | str | Unset = UNSET
    field_of_study_name: None | str | Unset = UNSET
    degree: None | str | Unset = UNSET
    degree_level: (
        None
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType2Type1
        | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType3Type1
        | Unset
    ) = UNSET
    grade: None | str | Unset = UNSET
    start_date: None | str | Unset = UNSET
    end_date: None | str | Unset = UNSET
    activities: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    school_logo_url: None | str | Unset = UNSET
    school_linkedin_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item_school_details_type_0 import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemSchoolDetailsType0,  # noqa: PLC0415
        )

        school_details: dict[str, Any] | None | Unset
        if isinstance(self.school_details, Unset):
            school_details = UNSET
        elif isinstance(
            self.school_details,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemSchoolDetailsType0,
        ):
            school_details = self.school_details.to_dict()
        else:
            school_details = self.school_details

        school_id: None | str | Unset
        if isinstance(self.school_id, Unset):
            school_id = UNSET
        else:
            school_id = self.school_id

        school_name: None | str | Unset
        if isinstance(self.school_name, Unset):
            school_name = UNSET
        else:
            school_name = self.school_name

        field_of_study_id: None | str | Unset
        if isinstance(self.field_of_study_id, Unset):
            field_of_study_id = UNSET
        else:
            field_of_study_id = self.field_of_study_id

        field_of_study_name: None | str | Unset
        if isinstance(self.field_of_study_name, Unset):
            field_of_study_name = UNSET
        else:
            field_of_study_name = self.field_of_study_name

        degree: None | str | Unset
        if isinstance(self.degree, Unset):
            degree = UNSET
        else:
            degree = self.degree

        degree_level: None | str | Unset
        if isinstance(self.degree_level, Unset):
            degree_level = UNSET
        elif isinstance(
            self.degree_level,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType1,
        ):
            degree_level = self.degree_level.value
        elif isinstance(
            self.degree_level,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType2Type1,
        ):
            degree_level = self.degree_level.value
        elif isinstance(
            self.degree_level,
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType3Type1,
        ):
            degree_level = self.degree_level.value
        else:
            degree_level = self.degree_level

        grade: None | str | Unset
        if isinstance(self.grade, Unset):
            grade = UNSET
        else:
            grade = self.grade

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

        activities: None | str | Unset
        if isinstance(self.activities, Unset):
            activities = UNSET
        else:
            activities = self.activities

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        school_logo_url: None | str | Unset
        if isinstance(self.school_logo_url, Unset):
            school_logo_url = UNSET
        else:
            school_logo_url = self.school_logo_url

        school_linkedin_url: None | str | Unset
        if isinstance(self.school_linkedin_url, Unset):
            school_linkedin_url = UNSET
        else:
            school_linkedin_url = self.school_linkedin_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if school_details is not UNSET:
            field_dict["school_details"] = school_details
        if school_id is not UNSET:
            field_dict["school_id"] = school_id
        if school_name is not UNSET:
            field_dict["school_name"] = school_name
        if field_of_study_id is not UNSET:
            field_dict["field_of_study_id"] = field_of_study_id
        if field_of_study_name is not UNSET:
            field_dict["field_of_study_name"] = field_of_study_name
        if degree is not UNSET:
            field_dict["degree"] = degree
        if degree_level is not UNSET:
            field_dict["degree_level"] = degree_level
        if grade is not UNSET:
            field_dict["grade"] = grade
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if activities is not UNSET:
            field_dict["activities"] = activities
        if notes is not UNSET:
            field_dict["notes"] = notes
        if school_logo_url is not UNSET:
            field_dict["school_logo_url"] = school_logo_url
        if school_linkedin_url is not UNSET:
            field_dict["school_linkedin_url"] = school_linkedin_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item_school_details_type_0 import (
            PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemSchoolDetailsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_school_details(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemSchoolDetailsType0
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                school_details_type_0 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemSchoolDetailsType0.from_dict(
                    data
                )

                return school_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemSchoolDetailsType0
                | Unset,
                data,
            )

        school_details = _parse_school_details(d.pop("school_details", UNSET))

        def _parse_school_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        school_id = _parse_school_id(d.pop("school_id", UNSET))

        def _parse_school_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        school_name = _parse_school_name(d.pop("school_name", UNSET))

        def _parse_field_of_study_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        field_of_study_id = _parse_field_of_study_id(d.pop("field_of_study_id", UNSET))

        def _parse_field_of_study_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        field_of_study_name = _parse_field_of_study_name(d.pop("field_of_study_name", UNSET))

        def _parse_degree(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        degree = _parse_degree(d.pop("degree", UNSET))

        def _parse_degree_level(
            data: object,
        ) -> (
            None
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType2Type1
            | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                degree_level_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType1(
                    data
                )

                return degree_level_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                degree_level_type_2_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType2Type1(
                    data
                )

                return degree_level_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                degree_level_type_3_type_1 = PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType3Type1(
                    data
                )

                return degree_level_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType2Type1
                | PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedEducationType0ItemDegreeLevelType3Type1
                | Unset,
                data,
            )

        degree_level = _parse_degree_level(d.pop("degree_level", UNSET))

        def _parse_grade(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grade = _parse_grade(d.pop("grade", UNSET))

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

        def _parse_activities(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activities = _parse_activities(d.pop("activities", UNSET))

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        def _parse_school_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        school_logo_url = _parse_school_logo_url(d.pop("school_logo_url", UNSET))

        def _parse_school_linkedin_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        school_linkedin_url = _parse_school_linkedin_url(d.pop("school_linkedin_url", UNSET))

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item = cls(
            school_details=school_details,
            school_id=school_id,
            school_name=school_name,
            field_of_study_id=field_of_study_id,
            field_of_study_name=field_of_study_name,
            degree=degree,
            degree_level=degree_level,
            grade=grade,
            start_date=start_date,
            end_date=end_date,
            activities=activities,
            notes=notes,
            school_logo_url=school_logo_url,
            school_linkedin_url=school_linkedin_url,
        )

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_detailed_education_type_0_item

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
