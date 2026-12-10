from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_saved_search_body_search_params_type_2_profile_search_params_job_title_v3_type_0_none_of_type_0_item_type_2_match_on_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType1,
)
from ..models.create_saved_search_body_search_params_type_2_profile_search_params_job_title_v3_type_0_none_of_type_0_item_type_2_match_on_type_2_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType2Type1,
)
from ..models.create_saved_search_body_search_params_type_2_profile_search_params_job_title_v3_type_0_none_of_type_0_item_type_2_match_on_type_3_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType3Type1,
)
from ..models.create_saved_search_body_search_params_type_2_profile_search_params_job_title_v3_type_0_none_of_type_0_item_type_2_type import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2Type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2")


@_attrs_define
class CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2:
    """
    Attributes:
        type_ (CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2Type):
        keyword_arrays (list[list[str]]):
        match_on
            (CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType1 |
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType2Type1 |
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType3Type1 |
            None | Unset):
    """

    type_: CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2Type
    keyword_arrays: list[list[str]]
    match_on: (
        CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType1
        | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType2Type1
        | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType3Type1
        | None
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        keyword_arrays = []
        for keyword_arrays_item_data in self.keyword_arrays:
            keyword_arrays_item = keyword_arrays_item_data

            keyword_arrays.append(keyword_arrays_item)

        match_on: None | str | Unset
        if isinstance(self.match_on, Unset):
            match_on = UNSET
        elif isinstance(
            self.match_on,
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType1,
        ):
            match_on = self.match_on.value
        elif isinstance(
            self.match_on,
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType2Type1,
        ):
            match_on = self.match_on.value
        elif isinstance(
            self.match_on,
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType3Type1,
        ):
            match_on = self.match_on.value
        else:
            match_on = self.match_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "keywordArrays": keyword_arrays,
            }
        )
        if match_on is not UNSET:
            field_dict["matchOn"] = match_on

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2Type(
            d.pop("type")
        )

        keyword_arrays = []
        _keyword_arrays = d.pop("keywordArrays")
        for keyword_arrays_item_data in _keyword_arrays:
            keyword_arrays_item = cast(list[str], keyword_arrays_item_data)

            keyword_arrays.append(keyword_arrays_item)

        def _parse_match_on(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType1
            | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType2Type1
            | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType3Type1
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
                match_on_type_1 = CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType1(
                    data
                )

                return match_on_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_on_type_2_type_1 = CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType2Type1(
                    data
                )

                return match_on_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_on_type_3_type_1 = CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType3Type1(
                    data
                )

                return match_on_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType1
                | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType2Type1
                | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsJobTitleV3Type0NoneOfType0ItemType2MatchOnType3Type1
                | None
                | Unset,
                data,
            )

        match_on = _parse_match_on(d.pop("matchOn", UNSET))

        create_saved_search_body_search_params_type_2_profile_search_params_job_title_v3_type_0_none_of_type_0_item_type_2 = cls(
            type_=type_,
            keyword_arrays=keyword_arrays,
            match_on=match_on,
        )

        create_saved_search_body_search_params_type_2_profile_search_params_job_title_v3_type_0_none_of_type_0_item_type_2.additional_properties = d
        return create_saved_search_body_search_params_type_2_profile_search_params_job_title_v3_type_0_none_of_type_0_item_type_2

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
