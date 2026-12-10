from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.email_hashes_response_200_output_results_item_type_0 import (
        EmailHashesResponse200OutputResultsItemType0,
    )
    from ..models.email_hashes_response_200_output_results_item_type_1 import (
        EmailHashesResponse200OutputResultsItemType1,
    )


T = TypeVar("T", bound="EmailHashesResponse200Output")


@_attrs_define
class EmailHashesResponse200Output:
    """
    Attributes:
        results (list[EmailHashesResponse200OutputResultsItemType0 | EmailHashesResponse200OutputResultsItemType1]): One
            result per supplied address, in the same order, so a response can be zipped against the input list.
    """

    results: list[EmailHashesResponse200OutputResultsItemType0 | EmailHashesResponse200OutputResultsItemType1]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.email_hashes_response_200_output_results_item_type_0 import (
            EmailHashesResponse200OutputResultsItemType0,  # noqa: PLC0415
        )

        results = []
        for results_item_data in self.results:
            results_item: dict[str, Any]
            if isinstance(results_item_data, EmailHashesResponse200OutputResultsItemType0):
                results_item = results_item_data.to_dict()
            else:
                results_item = results_item_data.to_dict()

            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.email_hashes_response_200_output_results_item_type_0 import (
            EmailHashesResponse200OutputResultsItemType0,  # noqa: PLC0415
        )
        from ..models.email_hashes_response_200_output_results_item_type_1 import (
            EmailHashesResponse200OutputResultsItemType1,  # noqa: PLC0415
        )

        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in _results:

            def _parse_results_item(
                data: object,
            ) -> EmailHashesResponse200OutputResultsItemType0 | EmailHashesResponse200OutputResultsItemType1:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    results_item_type_0 = EmailHashesResponse200OutputResultsItemType0.from_dict(data)

                    return results_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                results_item_type_1 = EmailHashesResponse200OutputResultsItemType1.from_dict(data)

                return results_item_type_1

            results_item = _parse_results_item(results_item_data)

            results.append(results_item)

        email_hashes_response_200_output = cls(
            results=results,
        )

        email_hashes_response_200_output.additional_properties = d
        return email_hashes_response_200_output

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
