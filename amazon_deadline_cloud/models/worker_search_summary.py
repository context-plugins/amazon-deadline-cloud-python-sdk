from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_deadline_cloud_search_api import StatusAwsDeadlineCloudSearchApiOrStr
from .host_properties_response import HostPropertiesResponse, HostPropertiesResponseDict


class WorkerSearchSummary(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="fleetId")
    """The fleet ID."""

    worker_id: Optional[str] = Field(default=UNSET, alias="workerId")
    """The worker ID."""

    status: Optional[StatusAwsDeadlineCloudSearchApiOrStr] = UNSET
    """The status of the worker search."""

    host_properties: Optional[HostPropertiesResponse] = Field(default=UNSET, alias="hostProperties")
    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user or system that created this resource."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time the resource was created."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""


class WorkerSearchSummaryDict(TypedDict):
    fleet_id: NotRequired[str]
    worker_id: NotRequired[str]
    status: NotRequired[StatusAwsDeadlineCloudSearchApiOrStr]
    host_properties: NotRequired[HostPropertiesResponseDict]
    created_by: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
