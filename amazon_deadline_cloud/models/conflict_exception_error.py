from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_aws_deadline_cloud_fleets_api import ReasonAwsDeadlineCloudFleetsApiOrStr


class ConflictExceptionError(SdkBaseModel):
    message: str
    reason: ReasonAwsDeadlineCloudFleetsApiOrStr
    """A description of the error."""

    resource_id: str = Field(alias="resourceId")
    """The identifier of the resource in use."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource in use."""

    context: Optional[dict[str, str]] = UNSET
    """Information about the resources in use when the exception was thrown."""


class ConflictExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonAwsDeadlineCloudFleetsApiOrStr
    resource_id: str
    resource_type: str
    context: NotRequired[dict[str, str]]
