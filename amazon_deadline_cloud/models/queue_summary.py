from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.blocked_reason_queue_summary import BlockedReasonQueueSummaryOrStr
from .enums.default_budget_action_queue_summary import DefaultBudgetActionQueueSummaryOrStr
from .enums.status_queue_summary import StatusQueueSummaryOrStr


class QueueSummary(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID."""

    queue_id: str = Field(alias="queueId")
    """The queue ID."""

    display_name: str = Field(alias="displayName")
    """The display name of the queue summary to update. This field can store any content. Escape or encode this content
    before displaying it on a webpage or any other system that might interpret the content of this field."""

    status: StatusQueueSummaryOrStr
    """That status of the queue."""

    default_budget_action: DefaultBudgetActionQueueSummaryOrStr = Field(alias="defaultBudgetAction")
    """The default action taken on a queue summary if a budget wasn't configured."""

    blocked_reason: Optional[BlockedReasonQueueSummaryOrStr] = Field(default=UNSET, alias="blockedReason")
    """The reason the queue is blocked, if applicable."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""


class QueueSummaryDict(TypedDict):
    farm_id: str
    queue_id: str
    display_name: str
    status: StatusQueueSummaryOrStr
    default_budget_action: DefaultBudgetActionQueueSummaryOrStr
    blocked_reason: NotRequired[BlockedReasonQueueSummaryOrStr]
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
