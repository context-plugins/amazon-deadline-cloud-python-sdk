from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_configuration import FleetConfiguration, FleetConfigurationDict
from .host_configuration import HostConfiguration, HostConfigurationDict


class FarmsFleets20231012Request(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """The display name of the fleet. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The description of the fleet. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    role_arn: str = Field(alias="roleArn")
    """The IAM role ARN for the role that the fleet's workers will use."""

    min_worker_count: Optional[int] = Field(default=UNSET, alias="minWorkerCount")
    """The minimum number of workers for the fleet."""

    max_worker_count: int = Field(alias="maxWorkerCount")
    """The maximum number of workers for the fleet. Deadline Cloud limits the number of workers to less than or equal to
    the fleet's maximum worker count. The service maintains eventual consistency for the worker count. If you make
    multiple rapid calls to CreateWorker before the field updates, you might exceed your fleet's maximum worker count.
    For example, if your maxWorkerCount is 10 and you currently have 9 workers, making two quick CreateWorker calls
    might successfully create 2 workers instead of 1, resulting in 11 total workers."""

    configuration: FleetConfiguration
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be
    empty strings."""

    host_configuration: Optional[HostConfiguration] = Field(default=UNSET, alias="hostConfiguration")


class FarmsFleets20231012RequestDict(TypedDict):
    display_name: str
    description: NotRequired[str]
    role_arn: str
    min_worker_count: NotRequired[int]
    max_worker_count: int
    configuration: FleetConfigurationDict
    tags: NotRequired[dict[str, str]]
    host_configuration: NotRequired[HostConfigurationDict]
