from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.run_status_aws_deadline_cloud_tasks_api import RunStatusAwsDeadlineCloudTasksApiOrStr
from .enums.target_run_status import TargetRunStatusOrStr
from .task_parameter_value import TaskParameterValue, TaskParameterValueDict


class GetTaskResponse(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The task ID."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    run_status: RunStatusAwsDeadlineCloudTasksApiOrStr = Field(alias="runStatus")
    """The run status for the task."""

    target_run_status: Optional[TargetRunStatusOrStr] = Field(default=UNSET, alias="targetRunStatus")
    """The run status with which to start the task."""

    failure_retry_count: Optional[int] = Field(default=UNSET, alias="failureRetryCount")
    """The number of times that the task failed and was retried."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time the resource started running."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    latest_session_action_id: Optional[str] = Field(default=UNSET, alias="latestSessionActionId")
    """The latest session action ID for the task."""

    parameters: Optional[dict[str, TaskParameterValue]] = UNSET
    """The parameters for the task."""


class GetTaskResponseDict(TypedDict):
    task_id: str
    created_at: RFC3339DateTime
    created_by: str
    run_status: RunStatusAwsDeadlineCloudTasksApiOrStr
    target_run_status: NotRequired[TargetRunStatusOrStr]
    failure_retry_count: NotRequired[int]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    latest_session_action_id: NotRequired[str]
    parameters: NotRequired[dict[str, TaskParameterValueDict]]
