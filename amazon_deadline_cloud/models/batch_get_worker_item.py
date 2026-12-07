from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_batch_get_worker_item import StatusBatchGetWorkerItemOrStr
from .host_properties_response import HostPropertiesResponse, HostPropertiesResponseDict
from .log_configuration import LogConfiguration, LogConfigurationDict


class BatchGetWorkerItem(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the worker."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID of the worker."""

    worker_id: str = Field(alias="workerId")
    """The worker ID."""

    host_properties: Optional[HostPropertiesResponse] = Field(default=UNSET, alias="hostProperties")
    status: StatusBatchGetWorkerItemOrStr
    """The status of the worker."""

    log: Optional[LogConfiguration] = UNSET
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""


class BatchGetWorkerItemDict(TypedDict):
    farm_id: str
    fleet_id: str
    worker_id: str
    host_properties: NotRequired[HostPropertiesResponseDict]
    status: StatusBatchGetWorkerItemOrStr
    log: NotRequired[LogConfigurationDict]
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
