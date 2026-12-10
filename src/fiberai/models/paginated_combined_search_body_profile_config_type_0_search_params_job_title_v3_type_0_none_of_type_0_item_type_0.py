from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0_match_on_type_1 import (
    PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType1,
)
from ..models.paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0_match_on_type_2_type_1 import (
    PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType2Type1,
)
from ..models.paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0_match_on_type_3_type_1 import (
    PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType3Type1,
)
from ..models.paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0_mode_type_1 import (
    PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType1,
)
from ..models.paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0_mode_type_2_type_1 import (
    PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType2Type1,
)
from ..models.paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0_mode_type_3_type_1 import (
    PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType3Type1,
)
from ..models.paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0_type import (
    PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0Type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0")


@_attrs_define
class PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0:
    """
    Attributes:
        type_ (PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0Type):
        term (str):
        exact (bool | None | Unset):
        mode (None |
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType1 |
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType2Type1 |
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType3Type1 |
            Unset):
        stemming (bool | None | Unset):
        match_on (None |
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType1 |
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType2Type1 |
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType3Type1 |
            Unset):
    """

    type_: PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0Type
    term: str
    exact: bool | None | Unset = UNSET
    mode: (
        None
        | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType1
        | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType2Type1
        | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType3Type1
        | Unset
    ) = UNSET
    stemming: bool | None | Unset = UNSET
    match_on: (
        None
        | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType1
        | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType2Type1
        | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType3Type1
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        term = self.term

        exact: bool | None | Unset
        if isinstance(self.exact, Unset):
            exact = UNSET
        else:
            exact = self.exact

        mode: None | str | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        elif isinstance(
            self.mode,
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType1,
        ):
            mode = self.mode.value
        elif isinstance(
            self.mode,
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType2Type1,
        ):
            mode = self.mode.value
        elif isinstance(
            self.mode,
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType3Type1,
        ):
            mode = self.mode.value
        else:
            mode = self.mode

        stemming: bool | None | Unset
        if isinstance(self.stemming, Unset):
            stemming = UNSET
        else:
            stemming = self.stemming

        match_on: None | str | Unset
        if isinstance(self.match_on, Unset):
            match_on = UNSET
        elif isinstance(
            self.match_on,
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType1,
        ):
            match_on = self.match_on.value
        elif isinstance(
            self.match_on,
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType2Type1,
        ):
            match_on = self.match_on.value
        elif isinstance(
            self.match_on,
            PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType3Type1,
        ):
            match_on = self.match_on.value
        else:
            match_on = self.match_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "term": term,
            }
        )
        if exact is not UNSET:
            field_dict["exact"] = exact
        if mode is not UNSET:
            field_dict["mode"] = mode
        if stemming is not UNSET:
            field_dict["stemming"] = stemming
        if match_on is not UNSET:
            field_dict["matchOn"] = match_on

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0Type(
            d.pop("type")
        )

        term = d.pop("term")

        def _parse_exact(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exact = _parse_exact(d.pop("exact", UNSET))

        def _parse_mode(
            data: object,
        ) -> (
            None
            | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType1
            | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType2Type1
            | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                mode_type_1 = PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType1(
                    data
                )

                return mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                mode_type_2_type_1 = PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType2Type1(
                    data
                )

                return mode_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                mode_type_3_type_1 = PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType3Type1(
                    data
                )

                return mode_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType1
                | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType2Type1
                | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0ModeType3Type1
                | Unset,
                data,
            )

        mode = _parse_mode(d.pop("mode", UNSET))

        def _parse_stemming(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        stemming = _parse_stemming(d.pop("stemming", UNSET))

        def _parse_match_on(
            data: object,
        ) -> (
            None
            | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType1
            | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType2Type1
            | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_on_type_1 = PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType1(
                    data
                )

                return match_on_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_on_type_2_type_1 = PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType2Type1(
                    data
                )

                return match_on_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                match_on_type_3_type_1 = PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType3Type1(
                    data
                )

                return match_on_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType1
                | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType2Type1
                | PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobTitleV3Type0NoneOfType0ItemType0MatchOnType3Type1
                | Unset,
                data,
            )

        match_on = _parse_match_on(d.pop("matchOn", UNSET))

        paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0 = cls(
            type_=type_,
            term=term,
            exact=exact,
            mode=mode,
            stemming=stemming,
            match_on=match_on,
        )

        paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0.additional_properties = d
        return paginated_combined_search_body_profile_config_type_0_search_params_job_title_v3_type_0_none_of_type_0_item_type_0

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
