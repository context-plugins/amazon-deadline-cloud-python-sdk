from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchedulingMaxPriorityOverride(SdkBaseModel):
    """Exactly one member is set."""

    always_schedule_first: Optional[dict[str, Any]] = Field(default=UNSET, alias="alwaysScheduleFirst")


class SchedulingMaxPriorityOverrideDict(TypedDict):
    always_schedule_first: NotRequired[dict[str, Any]]
