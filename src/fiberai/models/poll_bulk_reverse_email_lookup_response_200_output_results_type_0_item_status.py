from enum import StrEnum


class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemStatus(StrEnum):
    FAILED = "failed"
    FOUND = "found"
    NOT_FOUND = "not_found"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)
