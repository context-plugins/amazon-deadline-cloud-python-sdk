from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .budget_schedule import BudgetSchedule, BudgetScheduleDict
from .consumed_usages import ConsumedUsages, ConsumedUsagesDict
from .enums.status_get_budget_response import StatusGetBudgetResponseOrStr
from .response_budget_action import ResponseBudgetAction, ResponseBudgetActionDict
from .usage_tracking_resource import UsageTrackingResource, UsageTrackingResourceDict


class GetBudgetResponse(SdkBaseModel):
    budget_id: str = Field(alias="budgetId")
    """The budget ID."""

    usage_tracking_resource: UsageTrackingResource = Field(alias="usageTrackingResource")
    """Exactly one member is set."""

    status: StatusGetBudgetResponseOrStr
    """The status of the budget. ACTIVE–Get a budget being evaluated. INACTIVE–Get an inactive budget. This can include
    expired, canceled, or deleted statuses."""

    display_name: str = Field(alias="displayName")
    """The display name of the budget. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    approximate_dollar_limit: float = Field(alias="approximateDollarLimit")
    """The consumed usage limit for the budget."""

    usages: ConsumedUsages
    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    description: Optional[str] = UNSET
    """The description of the budget. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    actions: list[ResponseBudgetAction]
    """The budget actions for the budget."""

    schedule: BudgetSchedule
    """Exactly one member is set."""

    queue_stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="queueStoppedAt")
    """The date and time the queue stopped."""


class GetBudgetResponseDict(TypedDict):
    budget_id: str
    usage_tracking_resource: UsageTrackingResourceDict
    status: StatusGetBudgetResponseOrStr
    display_name: str
    approximate_dollar_limit: float
    usages: ConsumedUsagesDict
    created_by: str
    created_at: RFC3339DateTime
    updated_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    actions: list[ResponseBudgetActionDict]
    schedule: BudgetScheduleDict
    queue_stopped_at: NotRequired[RFC3339DateTime]
