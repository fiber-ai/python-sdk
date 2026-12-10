from enum import StrEnum


class PeopleSearchResponse200OutputDataItemCurrentJobType0ModalityType2Type1(StrEnum):
    HYBRID = "Hybrid"
    ON_SITE = "On-site"
    REMOTE = "Remote"

    def __str__(self) -> str:
        return str(self.value)
