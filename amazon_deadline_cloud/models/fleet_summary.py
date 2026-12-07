from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auto_scaling_status import AutoScalingStatusOrStr
from .enums.status_aws_deadline_cloud_fleets_api import StatusAwsDeadlineCloudFleetsApiOrStr
from .fleet_configuration import FleetConfiguration, FleetConfigurationDict


class FleetSummary(SdkBaseModel):
    fleet_id: str = Field(alias="fleetId")
    """The fleet ID."""

    farm_id: str = Field(alias="farmId")
    """The farm ID."""

    display_name: str = Field(alias="displayName")
    """The display name of the fleet summary to update. This field can store any content. Escape or encode this content
    before displaying it on a webpage or any other system that might interpret the content of this field."""

    status: StatusAwsDeadlineCloudFleetsApiOrStr
    """The status of the fleet."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A message that communicates a suspended status of the fleet."""

    auto_scaling_status: Optional[AutoScalingStatusOrStr] = Field(default=UNSET, alias="autoScalingStatus")
    """The Auto Scaling status of a fleet."""

    target_worker_count: Optional[int] = Field(default=UNSET, alias="targetWorkerCount")
    """The target number of workers in a fleet."""

    worker_count: int = Field(alias="workerCount")
    """The number of workers in the fleet summary."""

    min_worker_count: int = Field(alias="minWorkerCount")
    """The minimum number of workers in the fleet."""

    max_worker_count: int = Field(alias="maxWorkerCount")
    """The maximum number of workers specified in the fleet."""

    configuration: FleetConfiguration
    """Exactly one member is set."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""


class FleetSummaryDict(TypedDict):
    fleet_id: str
    farm_id: str
    display_name: str
    status: StatusAwsDeadlineCloudFleetsApiOrStr
    status_message: NotRequired[str]
    auto_scaling_status: NotRequired[AutoScalingStatusOrStr]
    target_worker_count: NotRequired[int]
    worker_count: int
    min_worker_count: int
    max_worker_count: int
    configuration: FleetConfigurationDict
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
