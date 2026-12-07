from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.run_status import RunStatusOrStr
from .enums.target_run_status_aws_deadline_cloud_search_api import TargetRunStatusAwsDeadlineCloudSearchApiOrStr
from .task_parameter_value import TaskParameterValue, TaskParameterValueDict


class TaskSearchSummary(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The task ID."""

    step_id: Optional[str] = Field(default=UNSET, alias="stepId")
    """The step ID."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The job ID."""

    queue_id: Optional[str] = Field(default=UNSET, alias="queueId")
    """The queue ID."""

    run_status: Optional[RunStatusOrStr] = Field(default=UNSET, alias="runStatus")
    """The run status of the task."""

    target_run_status: Optional[TargetRunStatusAwsDeadlineCloudSearchApiOrStr] = Field(
        default=UNSET, alias="targetRunStatus"
    )
    """The run status that the task is being updated to."""

    parameters: Optional[dict[str, TaskParameterValue]] = UNSET
    """The parameters to search for."""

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


class TaskSearchSummaryDict(TypedDict):
    task_id: NotRequired[str]
    step_id: NotRequired[str]
    job_id: NotRequired[str]
    queue_id: NotRequired[str]
    run_status: NotRequired[RunStatusOrStr]
    target_run_status: NotRequired[TargetRunStatusAwsDeadlineCloudSearchApiOrStr]
    parameters: NotRequired[dict[str, TaskParameterValueDict]]
    failure_retry_count: NotRequired[int]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    latest_session_action_id: NotRequired[str]
