from enum import StrEnum


class QuickPersonResolveResponse200OutputDataItemType0PersonType0CurrentJobType0ModalityType3Type1(StrEnum):
    HYBRID = "Hybrid"
    ON_SITE = "On-site"
    REMOTE = "Remote"

    def __str__(self) -> str:
        return str(self.value)
