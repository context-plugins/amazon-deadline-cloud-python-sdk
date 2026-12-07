from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.usage_type import UsageTypeOrStr
from .stats import Stats, StatsDict


class Statistics(SdkBaseModel):
    queue_id: Optional[str] = Field(default=UNSET, alias="queueId")
    """The queue ID."""

    fleet_id: Optional[str] = Field(default=UNSET, alias="fleetId")
    """The fleet ID."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The job ID."""

    job_name: Optional[str] = Field(default=UNSET, alias="jobName")
    """The job name."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The user ID."""

    usage_type: Optional[UsageTypeOrStr] = Field(default=UNSET, alias="usageType")
    """The type of usage for the statistics."""

    license_product: Optional[str] = Field(default=UNSET, alias="licenseProduct")
    """The licensed product."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The type of instance."""

    count: int
    """The number of instances in a list of statistics."""

    cost_in_usd: Stats = Field(alias="costInUsd")
    runtime_in_seconds: Stats = Field(alias="runtimeInSeconds")
    aggregation_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="aggregationStartTime")
    """The start time for the aggregation."""

    aggregation_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="aggregationEndTime")
    """The end time for the aggregation."""


class StatisticsDict(TypedDict):
    queue_id: NotRequired[str]
    fleet_id: NotRequired[str]
    job_id: NotRequired[str]
    job_name: NotRequired[str]
    user_id: NotRequired[str]
    usage_type: NotRequired[UsageTypeOrStr]
    license_product: NotRequired[str]
    instance_type: NotRequired[str]
    count: int
    cost_in_usd: StatsDict
    runtime_in_seconds: StatsDict
    aggregation_start_time: NotRequired[RFC3339DateTime]
    aggregation_end_time: NotRequired[RFC3339DateTime]
