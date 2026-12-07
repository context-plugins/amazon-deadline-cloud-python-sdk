from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PriorityBalancedSchedulingConfiguration(SdkBaseModel):
    rendering_task_buffer: Optional[int] = Field(default=UNSET, alias="renderingTaskBuffer")
    """The rendering task buffer controls worker stickiness. A worker only switches from its current job to another job
    at the same priority if the other job has fewer rendering tasks by more than this buffer value. Higher values make
    workers stickier to their current jobs. The default value is 1."""


class PriorityBalancedSchedulingConfigurationDict(TypedDict):
    rendering_task_buffer: NotRequired[int]
