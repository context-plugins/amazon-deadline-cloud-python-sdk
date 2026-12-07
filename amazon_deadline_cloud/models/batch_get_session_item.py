from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lifecycle_status_batch_get_session_item import LifecycleStatusBatchGetSessionItemOrStr
from .enums.target_lifecycle_status import TargetLifecycleStatusOrStr
from .host_properties_response import HostPropertiesResponse, HostPropertiesResponseDict
from .log_configuration import LogConfiguration, LogConfigurationDict


class BatchGetSessionItem(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the session."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the session."""

    job_id: str = Field(alias="jobId")
    """The job ID of the session."""

    session_id: str = Field(alias="sessionId")
    """The session ID."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID of the session."""

    worker_id: str = Field(alias="workerId")
    """The worker ID of the session."""

    started_at: RFC3339DateTime = Field(alias="startedAt")
    """The date and time the resource started running."""

    lifecycle_status: LifecycleStatusBatchGetSessionItemOrStr = Field(alias="lifecycleStatus")
    """The life cycle status of the session."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    target_lifecycle_status: Optional[TargetLifecycleStatusOrStr] = Field(default=UNSET, alias="targetLifecycleStatus")
    """The target life cycle status for the session."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    log: LogConfiguration
    host_properties: Optional[HostPropertiesResponse] = Field(default=UNSET, alias="hostProperties")
    worker_log: Optional[LogConfiguration] = Field(default=UNSET, alias="workerLog")


class BatchGetSessionItemDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    session_id: str
    fleet_id: str
    worker_id: str
    started_at: RFC3339DateTime
    lifecycle_status: LifecycleStatusBatchGetSessionItemOrStr
    ended_at: NotRequired[RFC3339DateTime]
    target_lifecycle_status: NotRequired[TargetLifecycleStatusOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    log: LogConfigurationDict
    host_properties: NotRequired[HostPropertiesResponseDict]
    worker_log: NotRequired[LogConfigurationDict]
