from enum import StrEnum


class ListDoNotContactEntriesResponse200OutputEntriesItemType1Type(StrEnum):
    PHONENUMBER = "phoneNumber"

    def __str__(self) -> str:
        return str(self.value)
