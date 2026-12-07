from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """Identifies the service that is being throttled."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """Identifies the quota that is being throttled."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The number of seconds a client should wait before retrying the request."""

    context: Optional[dict[str, str]] = UNSET
    """Information about the resources in use when the exception was thrown."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
    retry_after_seconds: NotRequired[int]
    context: NotRequired[dict[str, str]]
