from enum import StrEnum


class GetBillingHistoryResponse200OutputEntriesItemType2PurchaseType(StrEnum):
    AUTOTOPUP = "autoTopup"
    TOPUP = "topup"

    def __str__(self) -> str:
        return str(self.value)
