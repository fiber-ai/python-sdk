from enum import StrEnum


class GetSavedSearchRunCompaniesResponse200OutputCompaniesItemCompanyLiCompanyTypeType2Type1(StrEnum):
    EDUCATIONAL = "Educational"
    GOVERNMENT_AGENCY = "Government Agency"
    NONPROFIT = "Nonprofit"
    PARTNERSHIP = "Partnership"
    PRIVATELY_HELD = "Privately Held"
    PUBLIC_COMPANY = "Public Company"
    SELF_EMPLOYED = "Self-Employed"
    SELF_OWNED = "Self-Owned"

    def __str__(self) -> str:
        return str(self.value)
