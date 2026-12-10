from enum import StrEnum


class EmailHashesResponse200OutputResultsItemType1Status(StrEnum):
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)
