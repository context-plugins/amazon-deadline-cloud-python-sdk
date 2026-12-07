from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_configuration import FleetConfiguration, FleetConfigurationDict
from .host_configuration import HostConfiguration, HostConfigurationDict


class FarmsFleets20231012RequestUpdateFleet(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the fleet to update. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The description of the fleet to update. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role ARN that the fleet's workers assume while running jobs."""

    min_worker_count: Optional[int] = Field(default=UNSET, alias="minWorkerCount")
    """The minimum number of workers in the fleet."""

    max_worker_count: Optional[int] = Field(default=UNSET, alias="maxWorkerCount")
    """The maximum number of workers in the fleet. Deadline Cloud limits the number of workers to less than or equal to
    the fleet's maximum worker count. The service maintains eventual consistency for the worker count. If you make
    multiple rapid calls to CreateWorker before the field updates, you might exceed your fleet's maximum worker count.
    For example, if your maxWorkerCount is 10 and you currently have 9 workers, making two quick CreateWorker calls
    might successfully create 2 workers instead of 1, resulting in 11 total workers."""

    configuration: Optional[FleetConfiguration] = UNSET
    """Exactly one member is set."""

    host_configuration: Optional[HostConfiguration] = Field(default=UNSET, alias="hostConfiguration")


class FarmsFleets20231012RequestUpdateFleetDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    role_arn: NotRequired[str]
    min_worker_count: NotRequired[int]
    max_worker_count: NotRequired[int]
    configuration: NotRequired[FleetConfigurationDict]
    host_configuration: NotRequired[HostConfigurationDict]
