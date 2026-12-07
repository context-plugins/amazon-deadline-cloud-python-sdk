from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dependency_counts import DependencyCounts, DependencyCountsDict
from .enums.lifecycle_status_step_summary import LifecycleStatusStepSummaryOrStr
from .enums.target_task_run_status_step_summary import TargetTaskRunStatusStepSummaryOrStr
from .enums.task_run_status_step_summary import TaskRunStatusStepSummaryOrStr


class StepSummary(SdkBaseModel):
    step_id: str = Field(alias="stepId")
    """The step ID."""

    name: str
    """The name of the step."""

    lifecycle_status: LifecycleStatusStepSummaryOrStr = Field(alias="lifecycleStatus")
    """The life cycle status."""

    lifecycle_status_message: Optional[str] = Field(default=UNSET, alias="lifecycleStatusMessage")
    """A message that describes the lifecycle of the step."""

    task_run_status: TaskRunStatusStepSummaryOrStr = Field(alias="taskRunStatus")
    """The task run status for the job. PENDING–pending and waiting for resources. READY–ready to process.
    ASSIGNED–assigned and will run next on a worker. SCHEDULED–scheduled to run on a worker. INTERRUPTING–being
    interrupted. RUNNING–running on a worker. SUSPENDED–the task is suspended. CANCELED–the task has been canceled.
    FAILED–the task has failed. SUCCEEDED–the task has succeeded."""

    task_run_status_counts: dict[str, int] = Field(alias="taskRunStatusCounts")
    """The number of tasks running on the job."""

    task_failure_retry_count: Optional[int] = Field(default=UNSET, alias="taskFailureRetryCount")
    """The total number of times tasks from the step failed and were retried."""

    target_task_run_status: Optional[TargetTaskRunStatusStepSummaryOrStr] = Field(
        default=UNSET, alias="targetTaskRunStatus"
    )
    """The task status to update the job's tasks to."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time the resource started running."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    dependency_counts: Optional[DependencyCounts] = Field(default=UNSET, alias="dependencyCounts")


class StepSummaryDict(TypedDict):
    step_id: str
    name: str
    lifecycle_status: LifecycleStatusStepSummaryOrStr
    lifecycle_status_message: NotRequired[str]
    task_run_status: TaskRunStatusStepSummaryOrStr
    task_run_status_counts: dict[str, int]
    task_failure_retry_count: NotRequired[int]
    target_task_run_status: NotRequired[TargetTaskRunStatusStepSummaryOrStr]
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    dependency_counts: NotRequired[DependencyCountsDict]
