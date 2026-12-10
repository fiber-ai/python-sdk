from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_saved_search_body_search_params_type_2_profile_search_params_keywords_v2_type_0_clauses_item_match_mode_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType1,
)
from ..models.create_saved_search_body_search_params_type_2_profile_search_params_keywords_v2_type_0_clauses_item_match_mode_type_2_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType2Type1,
)
from ..models.create_saved_search_body_search_params_type_2_profile_search_params_keywords_v2_type_0_clauses_item_match_mode_type_3_type_1 import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType3Type1,
)
from ..models.create_saved_search_body_search_params_type_2_profile_search_params_keywords_v2_type_0_clauses_item_operator import (
    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemOperator,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItem")


@_attrs_define
class CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItem:
    """
    Attributes:
        terms (list[str]):
        operator (CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemOperator | Unset):
            Default: CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemOperator.OR.
        negate (bool | Unset):  Default: False.
        match_mode (CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType1 |
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType2Type1 |
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType3Type1 | None |
            Unset):
    """

    terms: list[str]
    operator: CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemOperator | Unset = (
        CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemOperator.OR
    )
    negate: bool | Unset = False
    match_mode: (
        CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType1
        | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType2Type1
        | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType3Type1
        | None
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        terms = self.terms

        operator: str | Unset = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator.value

        negate = self.negate

        match_mode: None | str | Unset
        if isinstance(self.match_mode, Unset):
            match_mode = UNSET
        elif isinstance(
            self.match_mode,
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType1,
        ):
            match_mode = self.match_mode.value
        elif isinstance(
            self.match_mode,
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType2Type1,
        ):
            match_mode = self.match_mode.value
        elif isinstance(
            self.match_mode,
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType3Type1,
        ):
            match_mode = self.match_mode.value
        else:
            match_mode = self.match_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "terms": terms,
            }
        )
        if operator is not UNSET:
            field_dict["operator"] = operator
        if negate is not UNSET:
            field_dict["negate"] = negate
        if match_mode is not UNSET:
            field_dict["matchMode"] = match_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        terms = cast(list[str], d.pop("terms"))

        _operator = d.pop("operator", UNSET)
        operator: CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemOperator | Unset
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemOperator(
                _operator
            )

        negate = d.pop("negate", UNSET)

        def _parse_match_mode(
            data: object,
        ) -> (
            CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType1
            | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType2Type1
            | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType3Type1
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
                    CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType1(
                        data
                    )
                )

                return match_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_mode_type_2_type_1 = CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType2Type1(
                    data
                )

                return match_mode_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_mode_type_3_type_1 = CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType3Type1(
                    data
                )

                return match_mode_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType1
                | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType2Type1
                | CreateSavedSearchBodySearchParamsType2ProfileSearchParamsKeywordsV2Type0ClausesItemMatchModeType3Type1
                | None
                | Unset,
                data,
            )

        match_mode = _parse_match_mode(d.pop("matchMode", UNSET))

        create_saved_search_body_search_params_type_2_profile_search_params_keywords_v2_type_0_clauses_item = cls(
            terms=terms,
            operator=operator,
            negate=negate,
            match_mode=match_mode,
        )

        create_saved_search_body_search_params_type_2_profile_search_params_keywords_v2_type_0_clauses_item.additional_properties = d
        return create_saved_search_body_search_params_type_2_profile_search_params_keywords_v2_type_0_clauses_item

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
