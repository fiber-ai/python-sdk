from enum import StrEnum


class ListOrganizationSettingDefinitionsResponse200OutputDefinitionsItemKey(StrEnum):
    TRACKERBASELINECAPTURESLACKALERTENABLED = "trackerBaselineCaptureSlackAlertEnabled"
    TRACKERCREDITSLACKALERTENABLED = "trackerCreditSlackAlertEnabled"
    TRACKERLISTREFRESHSLACKALERTENABLED = "trackerListRefreshSlackAlertEnabled"
    TRACKERUPCOMINGREFRESHSLACKALERTENABLED = "trackerUpcomingRefreshSlackAlertEnabled"

    def __str__(self) -> str:
        return str(self.value)
