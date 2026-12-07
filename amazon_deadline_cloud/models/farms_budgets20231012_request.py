from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budget_action_to_add import BudgetActionToAdd, BudgetActionToAddDict
from .budget_schedule import BudgetSchedule, BudgetScheduleDict
from .usage_tracking_resource import UsageTrackingResource, UsageTrackingResourceDict


class FarmsBudgets20231012Request(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """The display name of the budget. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The description of the budget. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    usage_tracking_resource: UsageTrackingResource = Field(alias="usageTrackingResource")
    """Exactly one member is set."""

    approximate_dollar_limit: float = Field(alias="approximateDollarLimit")
    """The dollar limit based on consumed usage."""

    actions: list[BudgetActionToAdd]
    """The budget actions to specify what happens when the budget runs out."""

    schedule: BudgetSchedule
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be
    empty strings."""


class FarmsBudgets20231012RequestDict(TypedDict):
    display_name: str
    description: NotRequired[str]
    usage_tracking_resource: UsageTrackingResourceDict
    approximate_dollar_limit: float
    actions: list[BudgetActionToAddDict]
    schedule: BudgetScheduleDict
    tags: NotRequired[dict[str, str]]
