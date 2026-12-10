from enum import StrEnum


class RemoveFromDoNotContactListResponse200OutputDataItemType2Reason(StrEnum):
    INVALID_EMAIL = "invalid_email"
    INVALID_PHONE = "invalid_phone"
    NOT_A_LINKEDIN_PROFILE_URL = "not_a_linkedin_profile_url"
    NO_IDENTIFIER = "no_identifier"
    PHONE_MISSING_COUNTRY_CODE = "phone_missing_country_code"
    UNSUPPORTED_LINKEDIN_URL = "unsupported_linkedin_url"

    def __str__(self) -> str:
        return str(self.value)
