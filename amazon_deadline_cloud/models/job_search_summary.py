from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lifecycle_status_job_summary import LifecycleStatusJobSummaryOrStr
from .enums.target_task_run_status_variant_dhwgbs import TargetTaskRunStatusVariantDhwgbsOrStr
from .enums.task_run_status_job_summary import TaskRunStatusJobSummaryOrStr
from .job_parameter import JobParameter, JobParameterDict


class JobSearchSummary(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The job ID."""

    queue_id: Optional[str] = Field(default=UNSET, alias="queueId")
    """The queue ID."""

    name: Optional[str] = UNSET
    """The job name."""

    lifecycle_status: Optional[LifecycleStatusJobSummaryOrStr] = Field(default=UNSET, alias="lifecycleStatus")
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
    """The total number of times tasks from the job failed and were retried."""

    priority: Optional[int] = UNSET
    """The job priority."""

    max_failed_tasks_count: Optional[int] = Field(default=UNSET, alias="maxFailedTasksCount")
    """The number of task failures before the job stops running and is marked as FAILED."""

    max_retries_per_task: Optional[int] = Field(default=UNSET, alias="maxRetriesPerTask")
    """The maximum number of retries for a job."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user or system that created this resource."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time the resource was created."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time the resource ended running."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time the resource started running."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    job_parameters: Optional[dict[str, JobParameter]] = Field(default=UNSET, alias="jobParameters")
    """The job parameters."""

    max_worker_count: Optional[int] = Field(default=UNSET, alias="maxWorkerCount")
    """The maximum number of worker hosts that can concurrently process a job. When the maxWorkerCount is reached, no
    more workers will be assigned to process the job, even if the fleets assigned to the job's queue has available
    workers. You can't set the maxWorkerCount to 0. If you set it to -1, there is no maximum number of workers. If you
    don't specify the maxWorkerCount, the default is -1."""

    source_job_id: Optional[str] = Field(default=UNSET, alias="sourceJobId")
    """The job ID for the source job."""


class JobSearchSummaryDict(TypedDict):
    job_id: NotRequired[str]
    queue_id: NotRequired[str]
    name: NotRequired[str]
    lifecycle_status: NotRequired[LifecycleStatusJobSummaryOrStr]
    lifecycle_status_message: NotRequired[str]
    task_run_status: NotRequired[TaskRunStatusJobSummaryOrStr]
    target_task_run_status: NotRequired[TargetTaskRunStatusVariantDhwgbsOrStr]
    task_run_status_counts: NotRequired[dict[str, int]]
    task_failure_retry_count: NotRequired[int]
    priority: NotRequired[int]
    max_failed_tasks_count: NotRequired[int]
    max_retries_per_task: NotRequired[int]
    created_by: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    job_parameters: NotRequired[dict[str, JobParameterDict]]
    max_worker_count: NotRequired[int]
    source_job_id: NotRequired[str]
