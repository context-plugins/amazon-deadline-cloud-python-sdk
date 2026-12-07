from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    reason: ReasonOrStr
    """A string that describes the reason the quota was exceeded."""

    resource_type: str = Field(alias="resourceType")
    """The type of the affected resource"""

    service_code: str = Field(alias="serviceCode")
    """Identifies the service that exceeded the quota."""

    quota_code: str = Field(alias="quotaCode")
    """Identifies the quota that has been exceeded."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The identifier of the affected resource."""

    context: Optional[dict[str, str]] = UNSET
    """Information about the resources in use when the exception was thrown."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonOrStr
    resource_type: str
    service_code: str
    quota_code: str
    resource_id: NotRequired[str]
    context: NotRequired[dict[str, str]]
