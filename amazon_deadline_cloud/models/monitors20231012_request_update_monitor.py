from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Monitors20231012RequestUpdateMonitor(SdkBaseModel):
    subdomain: Optional[str] = UNSET
    """The new value of the subdomain to use when forming the monitor URL."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The new value to use for the monitor's display name. This field can store any content. Escape or encode this
    content before displaying it on a webpage or any other system that might interpret the content of this field."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name of the new IAM role to use with the monitor."""


class Monitors20231012RequestUpdateMonitorDict(TypedDict):
    subdomain: NotRequired[str]
    display_name: NotRequired[str]
    role_arn: NotRequired[str]
