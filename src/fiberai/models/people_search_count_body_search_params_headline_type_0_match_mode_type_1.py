from enum import StrEnum


class PeopleSearchCountBodySearchParamsHeadlineType0MatchModeType1(StrEnum):
    EXACT = "exact"
    LOOSE = "loose"

    def __str__(self) -> str:
        return str(self.value)
