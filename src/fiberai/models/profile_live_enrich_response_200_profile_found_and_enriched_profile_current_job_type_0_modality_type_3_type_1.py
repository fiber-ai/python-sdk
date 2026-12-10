from enum import StrEnum


class ProfileLiveEnrichResponse200ProfileFoundAndEnrichedProfileCurrentJobType0ModalityType3Type1(StrEnum):
    HYBRID = "Hybrid"
    ON_SITE = "On-site"
    REMOTE = "Remote"

    def __str__(self) -> str:
        return str(self.value)
