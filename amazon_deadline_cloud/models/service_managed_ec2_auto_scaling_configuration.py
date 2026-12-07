from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceManagedEc2AutoScalingConfiguration(SdkBaseModel):
    standby_worker_count: Optional[int] = Field(default=UNSET, alias="standbyWorkerCount")
    """The number of idle workers maintained and ready to process incoming tasks. The default is 0."""

    worker_idle_duration_seconds: Optional[int] = Field(default=UNSET, alias="workerIdleDurationSeconds")
    """The number of seconds that a worker can remain idle before it is shut down. The default is 300 seconds (5
    minutes)."""

    scale_out_workers_per_minute: Optional[int] = Field(default=UNSET, alias="scaleOutWorkersPerMinute")
    """The number of workers that can be added per minute to the fleet. The default is 10 workers per minute."""


class ServiceManagedEc2AutoScalingConfigurationDict(TypedDict):
    standby_worker_count: NotRequired[int]
    worker_idle_duration_seconds: NotRequired[int]
    scale_out_workers_per_minute: NotRequired[int]
