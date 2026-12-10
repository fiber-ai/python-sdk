from enum import StrEnum


class SubmitBulkReverseEmailLookupResponse200OutputStatus(StrEnum):
    QUEUED = "queued"

    def __str__(self) -> str:
        return str(self.value)
