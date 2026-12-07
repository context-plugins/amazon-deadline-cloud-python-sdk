from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetMonitorResponse(SdkBaseModel):
    monitor_id: str = Field(alias="monitorId")
    """The unique identifier for the monitor."""

    display_name: str = Field(alias="displayName")
    """The name used to identify the monitor on the Deadline Cloud console. This field can store any content. Escape or
    encode this content before displaying it on a webpage or any other system that might interpret the content of this
    field."""

    subdomain: str
    """The subdomain used for the monitor URL. The full URL of the monitor is
    subdomain.Region.deadlinecloud.amazonaws.com."""

    url: str
    """The complete URL of the monitor. The full URL of the monitor is subdomain.Region.deadlinecloud.amazonaws.com."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name of the IAM role for the monitor. Users of the monitor use this role to access Deadline
    Cloud resources."""

    identity_center_instance_arn: str = Field(alias="identityCenterInstanceArn")
    """The Amazon Resource Name of the IAM Identity Center instance responsible for authenticating monitor users."""

    identity_center_region: Optional[str] = Field(default=UNSET, alias="identityCenterRegion")
    """The Region where IAM Identity Center is enabled."""

    identity_center_application_arn: str = Field(alias="identityCenterApplicationArn")
    """The Amazon Resource Name that the IAM Identity Center assigned to the monitor when it was created."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The UNIX timestamp of the date and time that the monitor was created."""

    created_by: str = Field(alias="createdBy")
    """The user name of the person that created the monitor."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The UNIX timestamp of the last date and time that the monitor was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user name of the person that last updated the monitor."""


class GetMonitorResponseDict(TypedDict):
    monitor_id: str
    display_name: str
    subdomain: str
    url: str
    role_arn: str
    identity_center_instance_arn: str
    identity_center_region: NotRequired[str]
    identity_center_application_arn: str
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
