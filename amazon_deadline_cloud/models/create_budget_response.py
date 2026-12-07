from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateBudgetResponse(SdkBaseModel):
    budget_id: str = Field(alias="budgetId")
    """The budget ID."""


class CreateBudgetResponseDict(TypedDict):
    budget_id: str
