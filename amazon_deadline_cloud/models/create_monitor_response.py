from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateMonitorResponse(SdkBaseModel):
    monitor_id: str = Field(alias="monitorId")
    """The unique identifier of the monitor."""

    identity_center_application_arn: str = Field(alias="identityCenterApplicationArn")
    """The Amazon Resource Name that IAM Identity Center assigns to the monitor."""


class CreateMonitorResponseDict(TypedDict):
    monitor_id: str
    identity_center_application_arn: str
