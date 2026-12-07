from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_deadline_cloud_queue_limit_associations_api import (
    StatusAwsDeadlineCloudQueueLimitAssociationsApiOrStr,
)


class GetQueueLimitAssociationResponse(SdkBaseModel):
    queue_id: str = Field(alias="queueId")
    """The unique identifier of the queue associated with the limit."""

    limit_id: str = Field(alias="limitId")
    """The unique identifier of the limit associated with the queue."""

    status: StatusAwsDeadlineCloudQueueLimitAssociationsApiOrStr
    """The current status of the limit."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The Unix timestamp of the date and time that the association was created."""

    created_by: str = Field(alias="createdBy")
    """The user identifier of the person that created the association."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp of the date and time that the association was last updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user identifier of the person that last updated the association."""


class GetQueueLimitAssociationResponseDict(TypedDict):
    queue_id: str
    limit_id: str
    status: StatusAwsDeadlineCloudQueueLimitAssociationsApiOrStr
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
