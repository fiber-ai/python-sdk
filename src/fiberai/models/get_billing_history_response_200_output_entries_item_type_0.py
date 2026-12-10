from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_billing_history_response_200_output_entries_item_type_0_purchase_type import (
    GetBillingHistoryResponse200OutputEntriesItemType0PurchaseType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_billing_history_response_200_output_entries_item_type_0_usage_period import (
        GetBillingHistoryResponse200OutputEntriesItemType0UsagePeriod,
    )


T = TypeVar("T", bound="GetBillingHistoryResponse200OutputEntriesItemType0")


@_attrs_define
class GetBillingHistoryResponse200OutputEntriesItemType0:
    """
    Attributes:
        success (bool): Whether the purchase succeeded. Failed purchases carry `failureReason` and the amount they
            attempted to charge instead of a receipt link.
        purchased_at (str): When the purchase was recorded (ISO 8601, UTC).
        purchase_type (GetBillingHistoryResponse200OutputEntriesItemType0PurchaseType): A subscription billing cycle.
        subscription_id (str): ID of the subscription this billing cycle belongs to.
        usage_period (GetBillingHistoryResponse200OutputEntriesItemType0UsagePeriod): The billing period this cycle
            opened.
        credits_added (int): The plan's credit allotment for this billing cycle.
        price_paid_cents (int | None | Unset): The amount paid for this billing cycle, in US cents (USD). Null when it
            could not be retrieved — open `receiptUrl` to see the exact charge.
        receipt_url (None | str | Unset): Link to view and download the invoice for this billing cycle. Null when it
            could not be retrieved.
    """

    success: bool
    purchased_at: str
    purchase_type: GetBillingHistoryResponse200OutputEntriesItemType0PurchaseType
    subscription_id: str
    usage_period: GetBillingHistoryResponse200OutputEntriesItemType0UsagePeriod
    credits_added: int
    price_paid_cents: int | None | Unset = UNSET
    receipt_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        purchased_at = self.purchased_at

        purchase_type = self.purchase_type.value

        subscription_id = self.subscription_id

        usage_period = self.usage_period.to_dict()

        credits_added = self.credits_added

        price_paid_cents: int | None | Unset
        if isinstance(self.price_paid_cents, Unset):
            price_paid_cents = UNSET
        else:
            price_paid_cents = self.price_paid_cents

        receipt_url: None | str | Unset
        if isinstance(self.receipt_url, Unset):
            receipt_url = UNSET
        else:
            receipt_url = self.receipt_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success": success,
                "purchasedAt": purchased_at,
                "purchaseType": purchase_type,
                "subscriptionId": subscription_id,
                "usagePeriod": usage_period,
                "creditsAdded": credits_added,
            }
        )
        if price_paid_cents is not UNSET:
            field_dict["pricePaidCents"] = price_paid_cents
        if receipt_url is not UNSET:
            field_dict["receiptUrl"] = receipt_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_billing_history_response_200_output_entries_item_type_0_usage_period import (
            GetBillingHistoryResponse200OutputEntriesItemType0UsagePeriod,  # noqa: PLC0415
        )

        d = dict(src_dict)
        success = d.pop("success")

        purchased_at = d.pop("purchasedAt")

        purchase_type = GetBillingHistoryResponse200OutputEntriesItemType0PurchaseType(d.pop("purchaseType"))

        subscription_id = d.pop("subscriptionId")

        usage_period = GetBillingHistoryResponse200OutputEntriesItemType0UsagePeriod.from_dict(d.pop("usagePeriod"))

        credits_added = d.pop("creditsAdded")

        def _parse_price_paid_cents(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_paid_cents = _parse_price_paid_cents(d.pop("pricePaidCents", UNSET))

        def _parse_receipt_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_url = _parse_receipt_url(d.pop("receiptUrl", UNSET))

        get_billing_history_response_200_output_entries_item_type_0 = cls(
            success=success,
            purchased_at=purchased_at,
            purchase_type=purchase_type,
            subscription_id=subscription_id,
            usage_period=usage_period,
            credits_added=credits_added,
            price_paid_cents=price_paid_cents,
            receipt_url=receipt_url,
        )

        get_billing_history_response_200_output_entries_item_type_0.additional_properties = d
        return get_billing_history_response_200_output_entries_item_type_0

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
