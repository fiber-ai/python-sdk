from enum import StrEnum


class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemStartDatePrecisionType1(
    StrEnum
):
    MONTH = "month"
    YEAR = "year"

    def __str__(self) -> str:
        return str(self.value)
