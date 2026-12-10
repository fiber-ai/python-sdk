from enum import StrEnum


class GetBillingHistoryResponse200OutputEntriesItemType2PaymentStatus(StrEnum):
    FAILED = "FAILED"

    def __str__(self) -> str:
        return str(self.value)
