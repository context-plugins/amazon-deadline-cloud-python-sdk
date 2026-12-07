from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budget_action_to_add import BudgetActionToAdd, BudgetActionToAddDict
from .budget_action_to_remove import BudgetActionToRemove, BudgetActionToRemoveDict
from .budget_schedule import BudgetSchedule, BudgetScheduleDict
from .enums.status_farms_budgets20231012_request import StatusFarmsBudgets20231012RequestOrStr


class FarmsBudgets20231012RequestUpdateBudget(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the budget to update. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The description of the budget to update. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    status: Optional[StatusFarmsBudgets20231012RequestOrStr] = UNSET
    """Updates the status of the budget. ACTIVE–The budget is being evaluated. INACTIVE–The budget is inactive. This can
    include Expired, Canceled, or deleted Deleted statuses."""

    approximate_dollar_limit: Optional[float] = Field(default=UNSET, alias="approximateDollarLimit")
    """The dollar limit to update on the budget. Based on consumed usage."""

    actions_to_add: Optional[list[BudgetActionToAdd]] = Field(default=UNSET, alias="actionsToAdd")
    """The budget actions to add. Budget actions specify what happens when the budget runs out."""

    actions_to_remove: Optional[list[BudgetActionToRemove]] = Field(default=UNSET, alias="actionsToRemove")
    """The budget actions to remove from the budget."""

    schedule: Optional[BudgetSchedule] = UNSET
    """Exactly one member is set."""


class FarmsBudgets20231012RequestUpdateBudgetDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusFarmsBudgets20231012RequestOrStr]
    approximate_dollar_limit: NotRequired[float]
    actions_to_add: NotRequired[list[BudgetActionToAddDict]]
    actions_to_remove: NotRequired[list[BudgetActionToRemoveDict]]
    schedule: NotRequired[BudgetScheduleDict]
