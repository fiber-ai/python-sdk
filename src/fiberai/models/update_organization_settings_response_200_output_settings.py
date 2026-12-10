from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UpdateOrganizationSettingsResponse200OutputSettings")


@_attrs_define
class UpdateOrganizationSettingsResponse200OutputSettings:
    """
    Attributes:
        tracker_baseline_capture_slack_alert_enabled (bool):  Default: True.
        tracker_list_refresh_slack_alert_enabled (bool):  Default: True.
        tracker_upcoming_refresh_slack_alert_enabled (bool):  Default: True.
        tracker_credit_slack_alert_enabled (bool):  Default: True.
    """

    tracker_baseline_capture_slack_alert_enabled: bool = True
    tracker_list_refresh_slack_alert_enabled: bool = True
    tracker_upcoming_refresh_slack_alert_enabled: bool = True
    tracker_credit_slack_alert_enabled: bool = True

    def to_dict(self) -> dict[str, Any]:
        tracker_baseline_capture_slack_alert_enabled = self.tracker_baseline_capture_slack_alert_enabled

        tracker_list_refresh_slack_alert_enabled = self.tracker_list_refresh_slack_alert_enabled

        tracker_upcoming_refresh_slack_alert_enabled = self.tracker_upcoming_refresh_slack_alert_enabled

        tracker_credit_slack_alert_enabled = self.tracker_credit_slack_alert_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "trackerBaselineCaptureSlackAlertEnabled": tracker_baseline_capture_slack_alert_enabled,
                "trackerListRefreshSlackAlertEnabled": tracker_list_refresh_slack_alert_enabled,
                "trackerUpcomingRefreshSlackAlertEnabled": tracker_upcoming_refresh_slack_alert_enabled,
                "trackerCreditSlackAlertEnabled": tracker_credit_slack_alert_enabled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tracker_baseline_capture_slack_alert_enabled = d.pop("trackerBaselineCaptureSlackAlertEnabled")

        tracker_list_refresh_slack_alert_enabled = d.pop("trackerListRefreshSlackAlertEnabled")

        tracker_upcoming_refresh_slack_alert_enabled = d.pop("trackerUpcomingRefreshSlackAlertEnabled")

        tracker_credit_slack_alert_enabled = d.pop("trackerCreditSlackAlertEnabled")

        update_organization_settings_response_200_output_settings = cls(
            tracker_baseline_capture_slack_alert_enabled=tracker_baseline_capture_slack_alert_enabled,
            tracker_list_refresh_slack_alert_enabled=tracker_list_refresh_slack_alert_enabled,
            tracker_upcoming_refresh_slack_alert_enabled=tracker_upcoming_refresh_slack_alert_enabled,
            tracker_credit_slack_alert_enabled=tracker_credit_slack_alert_enabled,
        )

        return update_organization_settings_response_200_output_settings
