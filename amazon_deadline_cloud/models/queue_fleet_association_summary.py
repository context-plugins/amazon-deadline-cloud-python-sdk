from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_queue_fleet_association_summary import StatusQueueFleetAssociationSummaryOrStr


class QueueFleetAssociationSummary(SdkBaseModel):
    queue_id: str = Field(alias="queueId")
    """The queue ID."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID."""

    status: StatusQueueFleetAssociationSummaryOrStr
    """The status of task scheduling in the queue-fleet association. ACTIVE–Association is active.
    STOP_SCHEDULING_AND_COMPLETE_TASKS–Association has stopped scheduling new tasks and is completing current tasks.
    STOP_SCHEDULING_AND_CANCEL_TASKS–Association has stopped scheduling new tasks and is canceling current tasks.
    STOPPED–Association has been stopped."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""


class QueueFleetAssociationSummaryDict(TypedDict):
    queue_id: str
    fleet_id: str
    status: StatusQueueFleetAssociationSummaryOrStr
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
