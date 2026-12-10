from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_billing_history_response_200_output_entries_item_type_1_credit_status import (
    GetBillingHistoryResponse200OutputEntriesItemType1CreditStatus,
)
from ..models.get_billing_history_response_200_output_entries_item_type_1_payment_status import (
    GetBillingHistoryResponse200OutputEntriesItemType1PaymentStatus,
)
from ..models.get_billing_history_response_200_output_entries_item_type_1_purchase_type import (
    GetBillingHistoryResponse200OutputEntriesItemType1PurchaseType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_billing_history_response_200_output_entries_item_type_1_usage_period import (
        GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriod,
    )


T = TypeVar("T", bound="GetBillingHistoryResponse200OutputEntriesItemType1")


@_attrs_define
class GetBillingHistoryResponse200OutputEntriesItemType1:
    """
    Attributes:
        success (bool): Whether the purchase succeeded. Failed purchases carry `failureReason` and the amount they
            attempted to charge instead of a receipt link.
        purchased_at (str): When the purchase was recorded (ISO 8601, UTC).
        purchase_type (GetBillingHistoryResponse200OutputEntriesItemType1PurchaseType): A one-off top-up or an automatic
            top-up.
        top_up_id (str): ID of this top-up.
        usage_period (GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriod): The billing period this top-up's
            credits were added to.
        credits_added (int): The credits this purchase grants. Confirm they were granted via `creditStatus`.
        price_paid_cents (int): The amount paid, in US cents (USD).
        payment_status (GetBillingHistoryResponse200OutputEntriesItemType1PaymentStatus): Whether the charge has settled
            ('PAID') or is still in flight ('NOT_STARTED').
        credit_status (GetBillingHistoryResponse200OutputEntriesItemType1CreditStatus): Whether the credits from this
            purchase were granted.
        receipt_url (None | str | Unset): Link to view and download the payment receipt. Null while the charge has not
            settled, and when it could not be retrieved.
    """

    success: bool
    purchased_at: str
    purchase_type: GetBillingHistoryResponse200OutputEntriesItemType1PurchaseType
    top_up_id: str
    usage_period: GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriod
    credits_added: int
    price_paid_cents: int
    payment_status: GetBillingHistoryResponse200OutputEntriesItemType1PaymentStatus
    credit_status: GetBillingHistoryResponse200OutputEntriesItemType1CreditStatus
    receipt_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        purchased_at = self.purchased_at

        purchase_type = self.purchase_type.value

        top_up_id = self.top_up_id

        usage_period = self.usage_period.to_dict()

        credits_added = self.credits_added

        price_paid_cents = self.price_paid_cents

        payment_status = self.payment_status.value

        credit_status = self.credit_status.value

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
                "topUpId": top_up_id,
                "usagePeriod": usage_period,
                "creditsAdded": credits_added,
                "pricePaidCents": price_paid_cents,
                "paymentStatus": payment_status,
                "creditStatus": credit_status,
            }
        )
        if receipt_url is not UNSET:
            field_dict["receiptUrl"] = receipt_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_billing_history_response_200_output_entries_item_type_1_usage_period import (
            GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriod,  # noqa: PLC0415
        )

        d = dict(src_dict)
        success = d.pop("success")

        purchased_at = d.pop("purchasedAt")

        purchase_type = GetBillingHistoryResponse200OutputEntriesItemType1PurchaseType(d.pop("purchaseType"))

        top_up_id = d.pop("topUpId")

        usage_period = GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriod.from_dict(d.pop("usagePeriod"))

        credits_added = d.pop("creditsAdded")

        price_paid_cents = d.pop("pricePaidCents")

        payment_status = GetBillingHistoryResponse200OutputEntriesItemType1PaymentStatus(d.pop("paymentStatus"))

        credit_status = GetBillingHistoryResponse200OutputEntriesItemType1CreditStatus(d.pop("creditStatus"))

        def _parse_receipt_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_url = _parse_receipt_url(d.pop("receiptUrl", UNSET))

        get_billing_history_response_200_output_entries_item_type_1 = cls(
            success=success,
            purchased_at=purchased_at,
            purchase_type=purchase_type,
            top_up_id=top_up_id,
            usage_period=usage_period,
            credits_added=credits_added,
            price_paid_cents=price_paid_cents,
            payment_status=payment_status,
            credit_status=credit_status,
            receipt_url=receipt_url,
        )

        get_billing_history_response_200_output_entries_item_type_1.additional_properties = d
        return get_billing_history_response_200_output_entries_item_type_1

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
