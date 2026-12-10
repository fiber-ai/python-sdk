from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.kitchen_sink_company_body_company_domain_type_0 import KitchenSinkCompanyBodyCompanyDomainType0
    from ..models.kitchen_sink_company_body_company_identifier_type_0 import (
        KitchenSinkCompanyBodyCompanyIdentifierType0,
    )
    from ..models.kitchen_sink_company_body_company_identifier_type_1 import (
        KitchenSinkCompanyBodyCompanyIdentifierType1,
    )
    from ..models.kitchen_sink_company_body_company_identifier_type_2 import (
        KitchenSinkCompanyBodyCompanyIdentifierType2,
    )
    from ..models.kitchen_sink_company_body_company_location_type_0 import KitchenSinkCompanyBodyCompanyLocationType0
    from ..models.kitchen_sink_company_body_company_name_type_0 import KitchenSinkCompanyBodyCompanyNameType0


T = TypeVar("T", bound="KitchenSinkCompanyBody")


@_attrs_define
class KitchenSinkCompanyBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        company_identifier (KitchenSinkCompanyBodyCompanyIdentifierType0 | KitchenSinkCompanyBodyCompanyIdentifierType1
            | KitchenSinkCompanyBodyCompanyIdentifierType2 | None | Unset): A unique identifier for the company. Accepts one
            of: linkedinSlug, linkedinUrl, or linkedinOrgID. Providing this increases the accuracy and speed of the lookup.
            If this is provided, you do not need to supply companyName or companyDomain.
        company_name (KitchenSinkCompanyBodyCompanyNameType0 | None | Unset):
        company_domain (KitchenSinkCompanyBodyCompanyDomainType0 | None | Unset):
        company_location (KitchenSinkCompanyBodyCompanyLocationType0 | None | Unset): Company headquarters location.
            Helps disambiguate companies with similar names or domains by boosting matches in the specified location.
        num_companies (int | Unset): Maximum number of company results to return. Sorted by best match. Defaults to 1.
            Default: 1.
        strict (bool | None | Unset): When true, the request is rejected with a 400 if it contains fields that are not
            part of this endpoint's schema, at any nesting depth. Use this to catch typos and misplaced fields that would
            otherwise be ignored.
    """

    api_key: str
    company_identifier: (
        KitchenSinkCompanyBodyCompanyIdentifierType0
        | KitchenSinkCompanyBodyCompanyIdentifierType1
        | KitchenSinkCompanyBodyCompanyIdentifierType2
        | None
        | Unset
    ) = UNSET
    company_name: KitchenSinkCompanyBodyCompanyNameType0 | None | Unset = UNSET
    company_domain: KitchenSinkCompanyBodyCompanyDomainType0 | None | Unset = UNSET
    company_location: KitchenSinkCompanyBodyCompanyLocationType0 | None | Unset = UNSET
    num_companies: int | Unset = 1
    strict: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.kitchen_sink_company_body_company_domain_type_0 import KitchenSinkCompanyBodyCompanyDomainType0  # noqa: PLC0415
        from ..models.kitchen_sink_company_body_company_identifier_type_0 import (
            KitchenSinkCompanyBodyCompanyIdentifierType0,  # noqa: PLC0415
        )
        from ..models.kitchen_sink_company_body_company_identifier_type_1 import (
            KitchenSinkCompanyBodyCompanyIdentifierType1,  # noqa: PLC0415
        )
        from ..models.kitchen_sink_company_body_company_identifier_type_2 import (
            KitchenSinkCompanyBodyCompanyIdentifierType2,  # noqa: PLC0415
        )
        from ..models.kitchen_sink_company_body_company_location_type_0 import (
            KitchenSinkCompanyBodyCompanyLocationType0,  # noqa: PLC0415
        )
        from ..models.kitchen_sink_company_body_company_name_type_0 import KitchenSinkCompanyBodyCompanyNameType0  # noqa: PLC0415

        api_key = self.api_key

        company_identifier: dict[str, Any] | None | Unset
        if isinstance(self.company_identifier, Unset):
            company_identifier = UNSET
        elif isinstance(self.company_identifier, KitchenSinkCompanyBodyCompanyIdentifierType0):
            company_identifier = self.company_identifier.to_dict()
        elif isinstance(self.company_identifier, KitchenSinkCompanyBodyCompanyIdentifierType1):
            company_identifier = self.company_identifier.to_dict()
        elif isinstance(self.company_identifier, KitchenSinkCompanyBodyCompanyIdentifierType2):
            company_identifier = self.company_identifier.to_dict()
        else:
            company_identifier = self.company_identifier

        company_name: dict[str, Any] | None | Unset
        if isinstance(self.company_name, Unset):
            company_name = UNSET
        elif isinstance(self.company_name, KitchenSinkCompanyBodyCompanyNameType0):
            company_name = self.company_name.to_dict()
        else:
            company_name = self.company_name

        company_domain: dict[str, Any] | None | Unset
        if isinstance(self.company_domain, Unset):
            company_domain = UNSET
        elif isinstance(self.company_domain, KitchenSinkCompanyBodyCompanyDomainType0):
            company_domain = self.company_domain.to_dict()
        else:
            company_domain = self.company_domain

        company_location: dict[str, Any] | None | Unset
        if isinstance(self.company_location, Unset):
            company_location = UNSET
        elif isinstance(self.company_location, KitchenSinkCompanyBodyCompanyLocationType0):
            company_location = self.company_location.to_dict()
        else:
            company_location = self.company_location

        num_companies = self.num_companies

        strict: bool | None | Unset
        if isinstance(self.strict, Unset):
            strict = UNSET
        else:
            strict = self.strict

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "apiKey": api_key,
            }
        )
        if company_identifier is not UNSET:
            field_dict["companyIdentifier"] = company_identifier
        if company_name is not UNSET:
            field_dict["companyName"] = company_name
        if company_domain is not UNSET:
            field_dict["companyDomain"] = company_domain
        if company_location is not UNSET:
            field_dict["companyLocation"] = company_location
        if num_companies is not UNSET:
            field_dict["numCompanies"] = num_companies
        if strict is not UNSET:
            field_dict["strict"] = strict

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kitchen_sink_company_body_company_domain_type_0 import KitchenSinkCompanyBodyCompanyDomainType0  # noqa: PLC0415
        from ..models.kitchen_sink_company_body_company_identifier_type_0 import (
            KitchenSinkCompanyBodyCompanyIdentifierType0,  # noqa: PLC0415
        )
        from ..models.kitchen_sink_company_body_company_identifier_type_1 import (
            KitchenSinkCompanyBodyCompanyIdentifierType1,  # noqa: PLC0415
        )
        from ..models.kitchen_sink_company_body_company_identifier_type_2 import (
            KitchenSinkCompanyBodyCompanyIdentifierType2,  # noqa: PLC0415
        )
        from ..models.kitchen_sink_company_body_company_location_type_0 import (
            KitchenSinkCompanyBodyCompanyLocationType0,  # noqa: PLC0415
        )
        from ..models.kitchen_sink_company_body_company_name_type_0 import KitchenSinkCompanyBodyCompanyNameType0  # noqa: PLC0415

        d = dict(src_dict)
        api_key = d.pop("apiKey")

        def _parse_company_identifier(
            data: object,
        ) -> (
            KitchenSinkCompanyBodyCompanyIdentifierType0
            | KitchenSinkCompanyBodyCompanyIdentifierType1
            | KitchenSinkCompanyBodyCompanyIdentifierType2
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_identifier_type_0 = KitchenSinkCompanyBodyCompanyIdentifierType0.from_dict(data)

                return company_identifier_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_identifier_type_1 = KitchenSinkCompanyBodyCompanyIdentifierType1.from_dict(data)

                return company_identifier_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_identifier_type_2 = KitchenSinkCompanyBodyCompanyIdentifierType2.from_dict(data)

                return company_identifier_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                KitchenSinkCompanyBodyCompanyIdentifierType0
                | KitchenSinkCompanyBodyCompanyIdentifierType1
                | KitchenSinkCompanyBodyCompanyIdentifierType2
                | None
                | Unset,
                data,
            )

        company_identifier = _parse_company_identifier(d.pop("companyIdentifier", UNSET))

        def _parse_company_name(data: object) -> KitchenSinkCompanyBodyCompanyNameType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_name_type_0 = KitchenSinkCompanyBodyCompanyNameType0.from_dict(data)

                return company_name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KitchenSinkCompanyBodyCompanyNameType0 | None | Unset, data)

        company_name = _parse_company_name(d.pop("companyName", UNSET))

        def _parse_company_domain(data: object) -> KitchenSinkCompanyBodyCompanyDomainType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_domain_type_0 = KitchenSinkCompanyBodyCompanyDomainType0.from_dict(data)

                return company_domain_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KitchenSinkCompanyBodyCompanyDomainType0 | None | Unset, data)

        company_domain = _parse_company_domain(d.pop("companyDomain", UNSET))

        def _parse_company_location(data: object) -> KitchenSinkCompanyBodyCompanyLocationType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                company_location_type_0 = KitchenSinkCompanyBodyCompanyLocationType0.from_dict(data)

                return company_location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KitchenSinkCompanyBodyCompanyLocationType0 | None | Unset, data)

        company_location = _parse_company_location(d.pop("companyLocation", UNSET))

        num_companies = d.pop("numCompanies", UNSET)

        def _parse_strict(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        strict = _parse_strict(d.pop("strict", UNSET))

        kitchen_sink_company_body = cls(
            api_key=api_key,
            company_identifier=company_identifier,
            company_name=company_name,
            company_domain=company_domain,
            company_location=company_location,
            num_companies=num_companies,
            strict=strict,
        )

        kitchen_sink_company_body.additional_properties = d
        return kitchen_sink_company_body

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
