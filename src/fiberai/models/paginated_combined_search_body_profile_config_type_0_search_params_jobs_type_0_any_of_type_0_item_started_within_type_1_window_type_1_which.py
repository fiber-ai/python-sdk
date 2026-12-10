from enum import StrEnum


class PaginatedCombinedSearchBodyProfileConfigType0SearchParamsJobsType0AnyOfType0ItemStartedWithinType1WindowType1Which(
    StrEnum
):
    CURRENT = "current"
    PREVIOUS = "previous"

    def __str__(self) -> str:
        return str(self.value)
