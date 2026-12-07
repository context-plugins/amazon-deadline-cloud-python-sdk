from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .priority_balanced_scheduling_configuration import (
    PriorityBalancedSchedulingConfiguration,
    PriorityBalancedSchedulingConfigurationDict,
)
from .weighted_balanced_scheduling_configuration import (
    WeightedBalancedSchedulingConfiguration,
    WeightedBalancedSchedulingConfigurationDict,
)


class SchedulingConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    priority_fifo: Optional[dict[str, Any]] = Field(default=UNSET, alias="priorityFifo")
    priority_balanced: Optional[PriorityBalancedSchedulingConfiguration] = Field(
        default=UNSET, alias="priorityBalanced"
    )
    weighted_balanced: Optional[WeightedBalancedSchedulingConfiguration] = Field(
        default=UNSET, alias="weightedBalanced"
    )


class SchedulingConfigurationDict(TypedDict):
    priority_fifo: NotRequired[dict[str, Any]]
    priority_balanced: NotRequired[PriorityBalancedSchedulingConfigurationDict]
    weighted_balanced: NotRequired[WeightedBalancedSchedulingConfigurationDict]
