from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .consumed_usages import ConsumedUsages, ConsumedUsagesDict
from .enums.status import StatusOrStr
from .usage_tracking_resource import UsageTrackingResource, UsageTrackingResourceDict


class BudgetSummary(SdkBaseModel):
    budget_id: str = Field(alias="budgetId")
    """The budget ID."""

    usage_tracking_resource: UsageTrackingResource = Field(alias="usageTrackingResource")
    """Exactly one member is set."""

    status: StatusOrStr
    """The status of the budget. ACTIVE–The budget is being evaluated. INACTIVE–The budget is inactive. This can include
    Expired, Canceled, or deleted Deleted statuses."""

    display_name: str = Field(alias="displayName")
    """The display name of the budget summary to update. This field can store any content. Escape or encode this content
    before displaying it on a webpage or any other system that might interpret the content of this field."""

    approximate_dollar_limit: float = Field(alias="approximateDollarLimit")
    """The approximate dollar limit of the budget."""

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
    """The description of the budget summary. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""


class BudgetSummaryDict(TypedDict):
    budget_id: str
    usage_tracking_resource: UsageTrackingResourceDict
    status: StatusOrStr
    display_name: str
    approximate_dollar_limit: float
    usages: ConsumedUsagesDict
    created_by: str
    created_at: RFC3339DateTime
    updated_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
