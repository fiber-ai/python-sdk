from enum import StrEnum


class PeopleSearchCountBodySearchParamsKeywordsV2Type0ClausesItemMatchModeType1(StrEnum):
    EXACT = "exact"
    LOOSE = "loose"

    def __str__(self) -> str:
        return str(self.value)
