from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_queue_limit_association_summary import StatusQueueLimitAssociationSummaryOrStr


class QueueLimitAssociationSummary(SdkBaseModel):
    queue_id: str = Field(alias="queueId")
    """The unique identifier of the queue in the association."""

    limit_id: str = Field(alias="limitId")
    """The unique identifier of the limit in the association."""

    status: StatusQueueLimitAssociationSummaryOrStr
    """The status of task scheduling in the queue-limit association. ACTIVE - Association is active.
    STOP_LIMIT_USAGE_AND_COMPLETE_TASKS - Association has stopped scheduling new tasks and is completing current tasks.
    STOP_LIMIT_USAGE_AND_CANCEL_TASKS - Association has stopped scheduling new tasks and is canceling current tasks.
    STOPPED - Association has been stopped."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The Unix timestamp of the date and time that the association was created."""

    created_by: str = Field(alias="createdBy")
    """The user identifier of the person that created the association."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp of the date and time that the association was last updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user identifier of the person that updated the association."""


class QueueLimitAssociationSummaryDict(TypedDict):
    queue_id: str
    limit_id: str
    status: StatusQueueLimitAssociationSummaryOrStr
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
