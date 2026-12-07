from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_response_budget_action import TypeResponseBudgetActionOrStr


class ResponseBudgetAction(SdkBaseModel):
    type_: TypeResponseBudgetActionOrStr = Field(alias="type")
    """The action taken on the budget once scheduling stops."""

    threshold_percentage: float = Field(alias="thresholdPercentage")
    """The percentage threshold for the budget."""

    description: Optional[str] = UNSET
    """The budget action description. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""


class ResponseBudgetActionDict(TypedDict):
    type_: TypeResponseBudgetActionOrStr
    threshold_percentage: float
    description: NotRequired[str]
