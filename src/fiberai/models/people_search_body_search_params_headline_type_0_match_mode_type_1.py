from enum import StrEnum


class PeopleSearchBodySearchParamsHeadlineType0MatchModeType1(StrEnum):
    EXACT = "exact"
    LOOSE = "loose"

    def __str__(self) -> str:
        return str(self.value)
