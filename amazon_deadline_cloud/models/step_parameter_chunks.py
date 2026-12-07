from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.range_constraint import RangeConstraintOrStr


class StepParameterChunks(SdkBaseModel):
    default_task_count: int = Field(alias="defaultTaskCount")
    """The number of tasks to combine into a single chunk by default."""

    target_runtime_seconds: Optional[int] = Field(default=UNSET, alias="targetRuntimeSeconds")
    """The number of seconds to aim for when forming chunks."""

    range_constraint: RangeConstraintOrStr = Field(alias="rangeConstraint")
    """Specifies whether the chunked ranges must be contiguous or can have gaps between them."""


class StepParameterChunksDict(TypedDict):
    default_task_count: int
    target_runtime_seconds: NotRequired[int]
    range_constraint: RangeConstraintOrStr
