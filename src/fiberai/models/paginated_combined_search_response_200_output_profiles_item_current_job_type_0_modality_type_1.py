from enum import StrEnum


class PaginatedCombinedSearchResponse200OutputProfilesItemCurrentJobType0ModalityType1(StrEnum):
    HYBRID = "Hybrid"
    ON_SITE = "On-site"
    REMOTE = "Remote"

    def __str__(self) -> str:
        return str(self.value)
