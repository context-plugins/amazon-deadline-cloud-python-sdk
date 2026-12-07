from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fixed_budget_schedule import FixedBudgetSchedule, FixedBudgetScheduleDict


class BudgetSchedule(SdkBaseModel):
    """Exactly one member is set."""

    fixed: Optional[FixedBudgetSchedule] = UNSET


class BudgetScheduleDict(TypedDict):
    fixed: NotRequired[FixedBudgetScheduleDict]
