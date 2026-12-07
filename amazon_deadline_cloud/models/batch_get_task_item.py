from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.run_status import RunStatusOrStr
from .enums.target_run_status import TargetRunStatusOrStr
from .task_parameter_value import TaskParameterValue, TaskParameterValueDict


class BatchGetTaskItem(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the task."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the task."""

    job_id: str = Field(alias="jobId")
    """The job ID of the task."""

    step_id: str = Field(alias="stepId")
    """The step ID of the task."""

    task_id: str = Field(alias="taskId")
    """The task ID."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    run_status: RunStatusOrStr = Field(alias="runStatus")
    """The run status of the task."""

    target_run_status: Optional[TargetRunStatusOrStr] = Field(default=UNSET, alias="targetRunStatus")
    """The run status with which to start the task."""

    failure_retry_count: Optional[int] = Field(default=UNSET, alias="failureRetryCount")
    """The number of times the task failed and was retried."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time the resource started running."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    latest_session_action_id: Optional[str] = Field(default=UNSET, alias="latestSessionActionId")
    """The latest session action for the task."""

    parameters: Optional[dict[str, TaskParameterValue]] = UNSET
    """The parameters for the task."""


class BatchGetTaskItemDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    step_id: str
    task_id: str
    created_at: RFC3339DateTime
    created_by: str
    run_status: RunStatusOrStr
    target_run_status: NotRequired[TargetRunStatusOrStr]
    failure_retry_count: NotRequired[int]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    latest_session_action_id: NotRequired[str]
    parameters: NotRequired[dict[str, TaskParameterValueDict]]
