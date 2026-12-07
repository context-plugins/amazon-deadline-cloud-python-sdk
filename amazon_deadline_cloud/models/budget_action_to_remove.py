from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_budget_action_to_remove import TypeBudgetActionToRemoveOrStr


class BudgetActionToRemove(SdkBaseModel):
    type_: TypeBudgetActionToRemoveOrStr = Field(alias="type")
    """The type of budget action to remove."""

    threshold_percentage: float = Field(alias="thresholdPercentage")
    """The percentage threshold for the budget action to remove."""


class BudgetActionToRemoveDict(TypedDict):
    type_: TypeBudgetActionToRemoveOrStr
    threshold_percentage: float
