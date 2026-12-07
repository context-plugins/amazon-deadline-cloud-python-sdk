from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_deadline_cloud_queue_fleet_associations_api import (
    StatusAwsDeadlineCloudQueueFleetAssociationsApiOrStr,
)


class GetQueueFleetAssociationResponse(SdkBaseModel):
    queue_id: str = Field(alias="queueId")
    """The queue ID for the queue-fleet association."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID for the queue-fleet association."""

    status: StatusAwsDeadlineCloudQueueFleetAssociationsApiOrStr
    """The status of the queue-fleet association."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""


class GetQueueFleetAssociationResponseDict(TypedDict):
    queue_id: str
    fleet_id: str
    status: StatusAwsDeadlineCloudQueueFleetAssociationsApiOrStr
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
