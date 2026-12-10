from enum import StrEnum


class GetBillingHistoryResponse200OutputEntriesItemType2UsagePeriodType(StrEnum):
    UPDATED = "updated"

    def __str__(self) -> str:
        return str(self.value)
