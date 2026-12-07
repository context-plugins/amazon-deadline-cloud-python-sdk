from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class BudgetActionToAdd(SdkBaseModel):
    type_: TypeOrStr = Field(alias="type")
    """The type of budget action to add."""

    threshold_percentage: float = Field(alias="thresholdPercentage")
    """The percentage threshold for the budget action to add."""

    description: Optional[str] = UNSET
    """A description for the budget action to add. This field can store any content. Escape or encode this content
    before displaying it on a webpage or any other system that might interpret the content of this field."""


class BudgetActionToAddDict(TypedDict):
    type_: TypeOrStr
    threshold_percentage: float
    description: NotRequired[str]
