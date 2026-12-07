from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.lifecycle_status_farms_queues_jobs_job_id20231012_request import (
    LifecycleStatusFarmsQueuesJobsJobId20231012RequestOrStr,
)
from .enums.target_task_run_status_variant_dhwgbs import TargetTaskRunStatusVariantDhwgbsOrStr


class FarmsQueuesJobsJobId20231012Request(SdkBaseModel):
    target_task_run_status: Optional[TargetTaskRunStatusVariantDhwgbsOrStr] = Field(
        default=UNSET, alias="targetTaskRunStatus"
    )
    """The task status to update the job's tasks to."""

    priority: Optional[int] = UNSET
    """The updated job priority."""

    max_failed_tasks_count: Optional[int] = Field(default=UNSET, alias="maxFailedTasksCount")
    """The number of task failures before the job stops running and is marked as FAILED."""

    max_retries_per_task: Optional[int] = Field(default=UNSET, alias="maxRetriesPerTask")
    """The maximum number of retries for a job."""

    lifecycle_status: Optional[LifecycleStatusFarmsQueuesJobsJobId20231012RequestOrStr] = Field(
        default=UNSET, alias="lifecycleStatus"
    )
    """The status of a job in its lifecycle. When you change the status of the job to ARCHIVED, the job can't be
    scheduled or archived. An archived jobs and its steps and tasks are deleted after 120 days. The job can't be
    recovered."""

    max_worker_count: Optional[int] = Field(default=UNSET, alias="maxWorkerCount")
    """The maximum number of worker hosts that can concurrently process a job. When the maxWorkerCount is reached, no
    more workers will be assigned to process the job, even if the fleets assigned to the job's queue has available
    workers. You can't set the maxWorkerCount to 0. If you set it to -1, there is no maximum number of workers. If you
    don't specify the maxWorkerCount, the default is -1. The maximum number of workers that can process tasks in the
    job."""

    name: Optional[str] = UNSET
    """The updated job name."""

    description: Optional[str] = UNSET
    """The updated job description."""


class FarmsQueuesJobsJobId20231012RequestDict(TypedDict):
    target_task_run_status: NotRequired[TargetTaskRunStatusVariantDhwgbsOrStr]
    priority: NotRequired[int]
    max_failed_tasks_count: NotRequired[int]
    max_retries_per_task: NotRequired[int]
    lifecycle_status: NotRequired[LifecycleStatusFarmsQueuesJobsJobId20231012RequestOrStr]
    max_worker_count: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
