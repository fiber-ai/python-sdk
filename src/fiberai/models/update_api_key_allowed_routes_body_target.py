from enum import StrEnum


class UpdateApiKeyAllowedRoutesBodyTarget(StrEnum):
    OTHER = "OTHER"
    SELF = "SELF"

    def __str__(self) -> str:
        return str(self.value)
