from enum import StrEnum


class GetBillingHistoryResponse200OutputEntriesItemType1PaymentStatus(StrEnum):
    NOT_STARTED = "NOT_STARTED"
    PAID = "PAID"

    def __str__(self) -> str:
        return str(self.value)
