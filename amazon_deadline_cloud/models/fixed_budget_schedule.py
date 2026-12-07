from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class FixedBudgetSchedule(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="startTime")
    """When the budget starts."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """When the budget ends."""


class FixedBudgetScheduleDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
