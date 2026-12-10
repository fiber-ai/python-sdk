from enum import StrEnum


class QuickPersonResolveResponse200OutputDataItemType0PersonType0DetailedWorkExperiencesType0ItemModalityType2Type1(
    StrEnum
):
    HYBRID = "Hybrid"
    ON_SITE = "On-site"
    REMOTE = "Remote"

    def __str__(self) -> str:
        return str(self.value)
