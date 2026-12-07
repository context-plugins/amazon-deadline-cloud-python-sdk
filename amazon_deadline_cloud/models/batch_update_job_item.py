from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.lifecycle_status_batch_update_job_item import LifecycleStatusBatchUpdateJobItemOrStr
from .enums.target_task_run_status_batch_update_job_item import TargetTaskRunStatusBatchUpdateJobItemOrStr


class BatchUpdateJobItem(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the job to update."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the job to update."""

    job_id: str = Field(alias="jobId")
    """The job ID of the job to update."""

    target_task_run_status: Optional[TargetTaskRunStatusBatchUpdateJobItemOrStr] = Field(
        default=UNSET, alias="targetTaskRunStatus"
    )
    """The task status to update the job's tasks to."""

    priority: Optional[int] = UNSET
    """The job priority to update."""

    max_failed_tasks_count: Optional[int] = Field(default=UNSET, alias="maxFailedTasksCount")
    """The number of task failures before the job stops running and is marked as FAILED."""

    max_retries_per_task: Optional[int] = Field(default=UNSET, alias="maxRetriesPerTask")
    """The maximum number of retries per failed tasks."""

    lifecycle_status: Optional[LifecycleStatusBatchUpdateJobItemOrStr] = Field(default=UNSET, alias="lifecycleStatus")
    """The status of a job in its lifecycle. When you change the status of the job to ARCHIVED, the job can't be
    scheduled or archived. An archived job and its steps and tasks are deleted after 120 days. The job can't be
    recovered."""

    max_worker_count: Optional[int] = Field(default=UNSET, alias="maxWorkerCount")
    """The maximum number of worker hosts that can concurrently process a job."""

    name: Optional[str] = UNSET
    """The name of the job to update."""

    description: Optional[str] = UNSET
    """The description of the job to update."""


class BatchUpdateJobItemDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    target_task_run_status: NotRequired[TargetTaskRunStatusBatchUpdateJobItemOrStr]
    priority: NotRequired[int]
    max_failed_tasks_count: NotRequired[int]
    max_retries_per_task: NotRequired[int]
    lifecycle_status: NotRequired[LifecycleStatusBatchUpdateJobItemOrStr]
    max_worker_count: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
