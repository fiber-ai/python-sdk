from enum import StrEnum


class PollBulkReverseEmailLookupResponse200OutputResultsType0ItemProfileType0DetailedWorkExperiencesType0ItemEmploymentTypeType0Item(
    StrEnum
):
    APPRENTICESHIP = "Apprenticeship"
    CONTRACT = "Contract"
    FREELANCE = "Freelance"
    FULL_TIME = "Full-time"
    INTERNSHIP = "Internship"
    OTHER = "Other"
    PART_TIME = "Part-time"
    SEASONAL = "Seasonal"
    SELF_EMPLOYED = "Self-employed"
    TEMPORARY = "Temporary"
    VOLUNTEER = "Volunteer"

    def __str__(self) -> str:
        return str(self.value)
