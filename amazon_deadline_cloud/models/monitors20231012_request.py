from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Monitors20231012Request(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """The name that you give the monitor that is displayed in the Deadline Cloud console. This field can store any
    content. Escape or encode this content before displaying it on a webpage or any other system that might interpret
    the content of this field."""

    identity_center_instance_arn: str = Field(alias="identityCenterInstanceArn")
    """The Amazon Resource Name of the IAM Identity Center instance that authenticates monitor users."""

    identity_center_region: Optional[str] = Field(default=UNSET, alias="identityCenterRegion")
    """The Region where IAM Identity Center is enabled. Required when IAM Identity Center is in a different Region than
    the monitor."""

    subdomain: str
    """The subdomain to use when creating the monitor URL. The full URL of the monitor is
    subdomain.Region.deadlinecloud.amazonaws.com."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name of the IAM role that the monitor uses to connect to Deadline Cloud. Every user that
    signs in to the monitor using IAM Identity Center uses this role to access Deadline Cloud resources."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to add to your monitor. Each tag consists of a tag key and a tag value. Tag keys and values are both
    required, but tag values can be empty strings."""


class Monitors20231012RequestDict(TypedDict):
    display_name: str
    identity_center_instance_arn: str
    identity_center_region: NotRequired[str]
    subdomain: str
    role_arn: str
    tags: NotRequired[dict[str, str]]
