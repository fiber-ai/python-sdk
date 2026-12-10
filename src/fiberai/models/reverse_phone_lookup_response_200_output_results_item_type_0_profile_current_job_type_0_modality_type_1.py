from enum import StrEnum


class ReversePhoneLookupResponse200OutputResultsItemType0ProfileCurrentJobType0ModalityType1(StrEnum):
    HYBRID = "Hybrid"
    ON_SITE = "On-site"
    REMOTE = "Remote"

    def __str__(self) -> str:
        return str(self.value)
