from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_api_key_allowed_routes_body_operation import UpdateApiKeyAllowedRoutesBodyOperation
from ..models.update_api_key_allowed_routes_body_target import UpdateApiKeyAllowedRoutesBodyTarget
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateApiKeyAllowedRoutesBody")


@_attrs_define
class UpdateApiKeyAllowedRoutesBody:
    """
    Attributes:
        api_key (str): Your Fiber API key
        operation (UpdateApiKeyAllowedRoutesBodyOperation): set: the key may call only the endpoints in routes. add:
            allow more endpoints on a key that already has a list. remove: take endpoints off that list (at least one must
            stay; revoke the key to block it completely). clear: let the key call every endpoint again.
        target (UpdateApiKeyAllowedRoutesBodyTarget | Unset): Which key to act on. SELF acts on the key that
            authenticates this request. OTHER acts on a different key in your organization, supplied in targetApiKey.
            Default: UpdateApiKeyAllowedRoutesBodyTarget.SELF.
        target_api_key (None | str | Unset): The key to act on when target is OTHER. Must belong to your organization.
            You can pass prefix, id, or the raw key. Omit when target is SELF.
        routes (list[str] | None | Unset): Endpoint paths, with or without the /v1 prefix, e.g. /v1/people-search. Paid
            and free endpoints can both be listed. Required for set, add and remove; ignored for clear.
    """

    api_key: str
    operation: UpdateApiKeyAllowedRoutesBodyOperation
    target: UpdateApiKeyAllowedRoutesBodyTarget | Unset = UpdateApiKeyAllowedRoutesBodyTarget.SELF
    target_api_key: None | str | Unset = UNSET
    routes: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        operation = self.operation.value

        target: str | Unset = UNSET
        if not isinstance(self.target, Unset):
            target = self.target.value

        target_api_key: None | str | Unset
        if isinstance(self.target_api_key, Unset):
            target_api_key = UNSET
        else:
            target_api_key = self.target_api_key

        routes: list[str] | None | Unset
        if isinstance(self.routes, Unset):
            routes = UNSET
        elif isinstance(self.routes, list):
            routes = self.routes

        else:
            routes = self.routes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "apiKey": api_key,
                "operation": operation,
            }
        )
        if target is not UNSET:
            field_dict["target"] = target
        if target_api_key is not UNSET:
            field_dict["targetApiKey"] = target_api_key
        if routes is not UNSET:
            field_dict["routes"] = routes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_key = d.pop("apiKey")

        operation = UpdateApiKeyAllowedRoutesBodyOperation(d.pop("operation"))

        _target = d.pop("target", UNSET)
        target: UpdateApiKeyAllowedRoutesBodyTarget | Unset
        if isinstance(_target, Unset):
            target = UNSET
        else:
            target = UpdateApiKeyAllowedRoutesBodyTarget(_target)

        def _parse_target_api_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_api_key = _parse_target_api_key(d.pop("targetApiKey", UNSET))

        def _parse_routes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                routes_type_0 = cast(list[str], data)

                return routes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        routes = _parse_routes(d.pop("routes", UNSET))

        update_api_key_allowed_routes_body = cls(
            api_key=api_key,
            operation=operation,
            target=target,
            target_api_key=target_api_key,
            routes=routes,
        )

        update_api_key_allowed_routes_body.additional_properties = d
        return update_api_key_allowed_routes_body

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
