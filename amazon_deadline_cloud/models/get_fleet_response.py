from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auto_scaling_status_get_fleet_response import AutoScalingStatusGetFleetResponseOrStr
from .enums.status_aws_deadline_cloud_fleets_api import StatusAwsDeadlineCloudFleetsApiOrStr
from .fleet_capabilities import FleetCapabilities, FleetCapabilitiesDict
from .fleet_configuration import FleetConfiguration, FleetConfigurationDict
from .host_configuration import HostConfiguration, HostConfigurationDict


class GetFleetResponse(SdkBaseModel):
    fleet_id: str = Field(alias="fleetId")
    """The fleet ID."""

    farm_id: str = Field(alias="farmId")
    """The farm ID of the farm in the fleet."""

    display_name: str = Field(alias="displayName")
    """The display name of the fleet. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    status: StatusAwsDeadlineCloudFleetsApiOrStr
    """The status of the fleet."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A message that communicates a suspended status of the fleet."""

    auto_scaling_status: Optional[AutoScalingStatusGetFleetResponseOrStr] = Field(
        default=UNSET, alias="autoScalingStatus"
    )
    """The Auto Scaling status of the fleet. Either GROWING, STEADY, or SHRINKING."""

    target_worker_count: Optional[int] = Field(default=UNSET, alias="targetWorkerCount")
    """The number of target workers in the fleet."""

    worker_count: int = Field(alias="workerCount")
    """The number of workers in the fleet."""

    min_worker_count: int = Field(alias="minWorkerCount")
    """The minimum number of workers specified in the fleet."""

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

    description: Optional[str] = UNSET
    """The description of the fleet. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    host_configuration: Optional[HostConfiguration] = Field(default=UNSET, alias="hostConfiguration")
    capabilities: Optional[FleetCapabilities] = UNSET
    role_arn: str = Field(alias="roleArn")
    """The IAM role ARN."""


class GetFleetResponseDict(TypedDict):
    fleet_id: str
    farm_id: str
    display_name: str
    status: StatusAwsDeadlineCloudFleetsApiOrStr
    status_message: NotRequired[str]
    auto_scaling_status: NotRequired[AutoScalingStatusGetFleetResponseOrStr]
    target_worker_count: NotRequired[int]
    worker_count: int
    min_worker_count: int
    max_worker_count: int
    configuration: FleetConfigurationDict
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    description: NotRequired[str]
    host_configuration: NotRequired[HostConfigurationDict]
    capabilities: NotRequired[FleetCapabilitiesDict]
    role_arn: str
