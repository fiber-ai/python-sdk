from enum import StrEnum


class PollBatchLiveEnrichResponse200OutputResultsItemProfileType0DetailedWorkExperiencesType0ItemModalityType3Type1(
    StrEnum
):
    HYBRID = "Hybrid"
    ON_SITE = "On-site"
    REMOTE = "Remote"

    def __str__(self) -> str:
        return str(self.value)
