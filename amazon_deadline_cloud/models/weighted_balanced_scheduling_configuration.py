from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduling_max_priority_override import SchedulingMaxPriorityOverride, SchedulingMaxPriorityOverrideDict
from .scheduling_min_priority_override import SchedulingMinPriorityOverride, SchedulingMinPriorityOverrideDict


class WeightedBalancedSchedulingConfiguration(SdkBaseModel):
    priority_weight: Optional[float] = Field(default=UNSET, alias="priorityWeight")
    """The weight applied to job priority in the scheduling formula. Higher values give more influence to job priority.
    A value of 0 means priority is ignored. The default value is 100.0."""

    error_weight: Optional[float] = Field(default=UNSET, alias="errorWeight")
    """The weight applied to the number of errors on a job. A negative value means jobs without errors are scheduled
    first. A value of 0 means errors are ignored. The default value is -10.0."""

    submission_time_weight: Optional[float] = Field(default=UNSET, alias="submissionTimeWeight")
    """The weight applied to job submission time. A positive value means earlier jobs are scheduled first. A value of 0
    means submission time is ignored. The default value is 3.0."""

    rendering_task_weight: Optional[float] = Field(default=UNSET, alias="renderingTaskWeight")
    """The weight applied to the number of tasks currently rendering on a job. A negative value means jobs that are not
    already rendering are scheduled next. A value of 0 means the rendering state is ignored. The default value is
    -100.0."""

    rendering_task_buffer: Optional[int] = Field(default=UNSET, alias="renderingTaskBuffer")
    """The rendering task buffer is subtracted from the number of rendering tasks before applying the rendering task
    weight. This creates a stickiness effect where workers prefer to stay with their current job. Higher values make
    workers stickier. The default value is 1. The buffer is only applied in the weight calculation for a job if the
    worker is currently assigned to that job."""

    max_priority_override: Optional[SchedulingMaxPriorityOverride] = Field(default=UNSET, alias="maxPriorityOverride")
    """Exactly one member is set."""

    min_priority_override: Optional[SchedulingMinPriorityOverride] = Field(default=UNSET, alias="minPriorityOverride")
    """Exactly one member is set."""


class WeightedBalancedSchedulingConfigurationDict(TypedDict):
    priority_weight: NotRequired[float]
    error_weight: NotRequired[float]
    submission_time_weight: NotRequired[float]
    rendering_task_weight: NotRequired[float]
    rendering_task_buffer: NotRequired[int]
    max_priority_override: NotRequired[SchedulingMaxPriorityOverrideDict]
    min_priority_override: NotRequired[SchedulingMinPriorityOverrideDict]
