from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateOrganizationSettingsBodySettings")


@_attrs_define
class UpdateOrganizationSettingsBodySettings:
    """The settings to change, each with its new value. Settings you leave out keep their current value.

    Attributes:
        tracker_baseline_capture_slack_alert_enabled (bool | Unset):  Default: True.
        tracker_list_refresh_slack_alert_enabled (bool | Unset):  Default: True.
        tracker_upcoming_refresh_slack_alert_enabled (bool | Unset):  Default: True.
        tracker_credit_slack_alert_enabled (bool | Unset):  Default: True.
    """

    tracker_baseline_capture_slack_alert_enabled: bool | Unset = True
    tracker_list_refresh_slack_alert_enabled: bool | Unset = True
    tracker_upcoming_refresh_slack_alert_enabled: bool | Unset = True
    tracker_credit_slack_alert_enabled: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        tracker_baseline_capture_slack_alert_enabled = self.tracker_baseline_capture_slack_alert_enabled

        tracker_list_refresh_slack_alert_enabled = self.tracker_list_refresh_slack_alert_enabled

        tracker_upcoming_refresh_slack_alert_enabled = self.tracker_upcoming_refresh_slack_alert_enabled

        tracker_credit_slack_alert_enabled = self.tracker_credit_slack_alert_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if tracker_baseline_capture_slack_alert_enabled is not UNSET:
            field_dict["trackerBaselineCaptureSlackAlertEnabled"] = tracker_baseline_capture_slack_alert_enabled
        if tracker_list_refresh_slack_alert_enabled is not UNSET:
            field_dict["trackerListRefreshSlackAlertEnabled"] = tracker_list_refresh_slack_alert_enabled
        if tracker_upcoming_refresh_slack_alert_enabled is not UNSET:
            field_dict["trackerUpcomingRefreshSlackAlertEnabled"] = tracker_upcoming_refresh_slack_alert_enabled
        if tracker_credit_slack_alert_enabled is not UNSET:
            field_dict["trackerCreditSlackAlertEnabled"] = tracker_credit_slack_alert_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tracker_baseline_capture_slack_alert_enabled = d.pop("trackerBaselineCaptureSlackAlertEnabled", UNSET)

        tracker_list_refresh_slack_alert_enabled = d.pop("trackerListRefreshSlackAlertEnabled", UNSET)

        tracker_upcoming_refresh_slack_alert_enabled = d.pop("trackerUpcomingRefreshSlackAlertEnabled", UNSET)

        tracker_credit_slack_alert_enabled = d.pop("trackerCreditSlackAlertEnabled", UNSET)

        update_organization_settings_body_settings = cls(
            tracker_baseline_capture_slack_alert_enabled=tracker_baseline_capture_slack_alert_enabled,
            tracker_list_refresh_slack_alert_enabled=tracker_list_refresh_slack_alert_enabled,
            tracker_upcoming_refresh_slack_alert_enabled=tracker_upcoming_refresh_slack_alert_enabled,
            tracker_credit_slack_alert_enabled=tracker_credit_slack_alert_enabled,
        )

        return update_organization_settings_body_settings
