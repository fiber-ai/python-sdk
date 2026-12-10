from enum import StrEnum


class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0CurrentJobType0EndDatePrecisionType1(
    StrEnum
):
    MONTH = "month"
    YEAR = "year"

    def __str__(self) -> str:
        return str(self.value)
