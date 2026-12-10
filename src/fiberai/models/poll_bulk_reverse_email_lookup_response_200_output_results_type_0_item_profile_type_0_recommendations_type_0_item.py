from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0RecommendationsType0Item"
)


@_attrs_define
class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0RecommendationsType0Item:
    """
    Attributes:
        recommender_name (None | str | Unset):
        recommender_linkedin_profile_id (None | str | Unset):
        recommendation (None | str | Unset):
    """

    recommender_name: None | str | Unset = UNSET
    recommender_linkedin_profile_id: None | str | Unset = UNSET
    recommendation: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recommender_name: None | str | Unset
        if isinstance(self.recommender_name, Unset):
            recommender_name = UNSET
        else:
            recommender_name = self.recommender_name

        recommender_linkedin_profile_id: None | str | Unset
        if isinstance(self.recommender_linkedin_profile_id, Unset):
            recommender_linkedin_profile_id = UNSET
        else:
            recommender_linkedin_profile_id = self.recommender_linkedin_profile_id

        recommendation: None | str | Unset
        if isinstance(self.recommendation, Unset):
            recommendation = UNSET
        else:
            recommendation = self.recommendation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if recommender_name is not UNSET:
            field_dict["recommender_name"] = recommender_name
        if recommender_linkedin_profile_id is not UNSET:
            field_dict["recommender_linkedin_profile_id"] = recommender_linkedin_profile_id
        if recommendation is not UNSET:
            field_dict["recommendation"] = recommendation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_recommender_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recommender_name = _parse_recommender_name(d.pop("recommender_name", UNSET))

        def _parse_recommender_linkedin_profile_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recommender_linkedin_profile_id = _parse_recommender_linkedin_profile_id(
            d.pop("recommender_linkedin_profile_id", UNSET)
        )

        def _parse_recommendation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recommendation = _parse_recommendation(d.pop("recommendation", UNSET))

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_recommendations_type_0_item = cls(
            recommender_name=recommender_name,
            recommender_linkedin_profile_id=recommender_linkedin_profile_id,
            recommendation=recommendation,
        )

        poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_recommendations_type_0_item.additional_properties = d
        return poll_bulk_reverse_email_lookup_response_200_output_results_type_0_item_profile_type_0_recommendations_type_0_item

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
