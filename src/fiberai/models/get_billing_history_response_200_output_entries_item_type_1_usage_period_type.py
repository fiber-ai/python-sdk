from enum import StrEnum


class GetBillingHistoryResponse200OutputEntriesItemType1UsagePeriodType(StrEnum):
    UPDATED = "updated"

    def __str__(self) -> str:
        return str(self.value)
