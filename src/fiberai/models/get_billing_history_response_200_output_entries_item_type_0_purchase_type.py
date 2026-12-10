from enum import StrEnum


class GetBillingHistoryResponse200OutputEntriesItemType0PurchaseType(StrEnum):
    SUBSCRIPTION = "subscription"

    def __str__(self) -> str:
        return str(self.value)
