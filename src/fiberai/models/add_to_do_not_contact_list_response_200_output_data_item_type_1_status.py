from enum import StrEnum


class AddToDoNotContactListResponse200OutputDataItemType1Status(StrEnum):
    ALREADY_PRESENT = "already_present"

    def __str__(self) -> str:
        return str(self.value)
