from enum import StrEnum


class GetSavedSearchRunProfilesResponse200OutputProfilesItemProfileCurrentJobType0ModalityType3Type1(StrEnum):
    HYBRID = "Hybrid"
    ON_SITE = "On-site"
    REMOTE = "Remote"

    def __str__(self) -> str:
        return str(self.value)
