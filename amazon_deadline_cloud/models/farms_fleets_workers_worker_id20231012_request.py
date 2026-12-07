from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_farms_fleets_workers_worker_id20231012_request import (
    StatusFarmsFleetsWorkersWorkerId20231012RequestOrStr,
)
from .host_properties_request import HostPropertiesRequest, HostPropertiesRequestDict
from .worker_capabilities import WorkerCapabilities, WorkerCapabilitiesDict


class FarmsFleetsWorkersWorkerId20231012Request(SdkBaseModel):
    status: Optional[StatusFarmsFleetsWorkersWorkerId20231012RequestOrStr] = UNSET
    """The worker status to update."""

    capabilities: Optional[WorkerCapabilities] = UNSET
    host_properties: Optional[HostPropertiesRequest] = Field(default=UNSET, alias="hostProperties")


class FarmsFleetsWorkersWorkerId20231012RequestDict(TypedDict):
    status: NotRequired[StatusFarmsFleetsWorkersWorkerId20231012RequestOrStr]
    capabilities: NotRequired[WorkerCapabilitiesDict]
    host_properties: NotRequired[HostPropertiesRequestDict]
