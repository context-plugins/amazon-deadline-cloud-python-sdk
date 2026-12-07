from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lifecycle_status_step_search_summary import LifecycleStatusStepSearchSummaryOrStr
from .enums.target_task_run_status_variant_dhwgbs import TargetTaskRunStatusVariantDhwgbsOrStr
from .enums.task_run_status_job_summary import TaskRunStatusJobSummaryOrStr
from .parameter_space import ParameterSpace, ParameterSpaceDict


class StepSearchSummary(SdkBaseModel):
    step_id: Optional[str] = Field(default=UNSET, alias="stepId")
    """The step ID."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The job ID."""

    queue_id: Optional[str] = Field(default=UNSET, alias="queueId")
    """The queue ID."""

    name: Optional[str] = UNSET
    """The step name."""

    lifecycle_status: Optional[LifecycleStatusStepSearchSummaryOrStr] = Field(default=UNSET, alias="lifecycleStatus")
    """The life cycle status."""

    lifecycle_status_message: Optional[str] = Field(default=UNSET, alias="lifecycleStatusMessage")
    """The life cycle status message."""

    task_run_status: Optional[TaskRunStatusJobSummaryOrStr] = Field(default=UNSET, alias="taskRunStatus")
    """The task run status for the job. PENDING–pending and waiting for resources. READY–ready to be processed.
    ASSIGNED–assigned and will run next on a worker. SCHEDULED–scheduled to be run on a worker. INTERRUPTING–being
    interrupted. RUNNING–running on a worker. SUSPENDED–the task is suspended. CANCELED–the task has been canceled.
    FAILED–the task has failed. SUCCEEDED–the task has succeeded."""

    target_task_run_status: Optional[TargetTaskRunStatusVariantDhwgbsOrStr] = Field(
        default=UNSET, alias="targetTaskRunStatus"
    )
    """The task status to update the job's tasks to."""

    task_run_status_counts: Optional[dict[str, int]] = Field(default=UNSET, alias="taskRunStatusCounts")
    """The number of tasks running on the job."""

    task_failure_retry_count: Optional[int] = Field(default=UNSET, alias="taskFailureRetryCount")
    """The total number of times tasks from the step failed and were retried."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time the resource was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user or system that created this resource."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time the resource started running."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    parameter_space: Optional[ParameterSpace] = Field(default=UNSET, alias="parameterSpace")


class StepSearchSummaryDict(TypedDict):
    step_id: NotRequired[str]
    job_id: NotRequired[str]
    queue_id: NotRequired[str]
    name: NotRequired[str]
    lifecycle_status: NotRequired[LifecycleStatusStepSearchSummaryOrStr]
    lifecycle_status_message: NotRequired[str]
    task_run_status: NotRequired[TaskRunStatusJobSummaryOrStr]
    target_task_run_status: NotRequired[TargetTaskRunStatusVariantDhwgbsOrStr]
    task_run_status_counts: NotRequired[dict[str, int]]
    task_failure_retry_count: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    parameter_space: NotRequired[ParameterSpaceDict]
