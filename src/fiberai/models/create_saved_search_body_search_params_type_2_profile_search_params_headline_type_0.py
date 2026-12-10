from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_saved_search_body_search_params_type_2_profile_search_params_headline_type_0_match_mode_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType1,
)
from ..models.create_saved_search_body_search_params_type_2_profile_search_params_headline_type_0_match_mode_type_2_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType2Type1,
)
from ..models.create_saved_search_body_search_params_type_2_profile_search_params_headline_type_0_match_mode_type_3_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType3Type1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0")


@_attrs_define
class CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0:
    """
    Attributes:
        any_of (list[str] | None | Unset):
        all_of (list[str] | None | Unset):
        none_of (list[str] | None | Unset):
        match_mode (CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType1 |
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType2Type1 |
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType3Type1 | None | Unset):
    """

    any_of: list[str] | None | Unset = UNSET
    all_of: list[str] | None | Unset = UNSET
    none_of: list[str] | None | Unset = UNSET
    match_mode: (
        CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType1
        | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType2Type1
        | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType3Type1
        | None
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        any_of: list[str] | None | Unset
        if isinstance(self.any_of, Unset):
            any_of = UNSET
        elif isinstance(self.any_of, list):
            any_of = self.any_of

        else:
            any_of = self.any_of

        all_of: list[str] | None | Unset
        if isinstance(self.all_of, Unset):
            all_of = UNSET
        elif isinstance(self.all_of, list):
            all_of = self.all_of

        else:
            all_of = self.all_of

        none_of: list[str] | None | Unset
        if isinstance(self.none_of, Unset):
            none_of = UNSET
        elif isinstance(self.none_of, list):
            none_of = self.none_of

        else:
            none_of = self.none_of

        match_mode: None | str | Unset
        if isinstance(self.match_mode, Unset):
            match_mode = UNSET
        elif isinstance(
            self.match_mode, CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType1
        ):
            match_mode = self.match_mode.value
        elif isinstance(
            self.match_mode, CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType2Type1
        ):
            match_mode = self.match_mode.value
        elif isinstance(
            self.match_mode, CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType3Type1
        ):
            match_mode = self.match_mode.value
        else:
            match_mode = self.match_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if any_of is not UNSET:
            field_dict["anyOf"] = any_of
        if all_of is not UNSET:
            field_dict["allOf"] = all_of
        if none_of is not UNSET:
            field_dict["noneOf"] = none_of
        if match_mode is not UNSET:
            field_dict["matchMode"] = match_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_any_of(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                any_of_type_0 = cast(list[str], data)

                return any_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        any_of = _parse_any_of(d.pop("anyOf", UNSET))

        def _parse_all_of(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                all_of_type_0 = cast(list[str], data)

                return all_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        all_of = _parse_all_of(d.pop("allOf", UNSET))

        def _parse_none_of(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                none_of_type_0 = cast(list[str], data)

                return none_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        none_of = _parse_none_of(d.pop("noneOf", UNSET))

        def _parse_match_mode(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType1
            | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType2Type1
            | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType3Type1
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
                match_mode_type_1 = (
                    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType1(data)
                )

                return match_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_mode_type_2_type_1 = (
                    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType2Type1(data)
                )

                return match_mode_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_mode_type_3_type_1 = (
                    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType3Type1(data)
                )

                return match_mode_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType1
                | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType2Type1
                | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsHeadlineType0MatchModeType3Type1
                | None
                | Unset,
                data,
            )

        match_mode = _parse_match_mode(d.pop("matchMode", UNSET))

        create_saved_search_body_search_params_type_2_profile_search_params_headline_type_0 = cls(
            any_of=any_of,
            all_of=all_of,
            none_of=none_of,
            match_mode=match_mode,
        )

        create_saved_search_body_search_params_type_2_profile_search_params_headline_type_0.additional_properties = d
        return create_saved_search_body_search_params_type_2_profile_search_params_headline_type_0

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
