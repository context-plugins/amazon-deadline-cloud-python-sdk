from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchedulingMinPriorityOverride(SdkBaseModel):
    """Exactly one member is set."""

    always_schedule_last: Optional[dict[str, Any]] = Field(default=UNSET, alias="alwaysScheduleLast")


class SchedulingMinPriorityOverrideDict(TypedDict):
    always_schedule_last: NotRequired[dict[str, Any]]
