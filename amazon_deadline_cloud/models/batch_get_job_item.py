from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attachments import Attachments, AttachmentsDict
from .enums.lifecycle_status_aws_deadline_cloud_operations_api import LifecycleStatusAwsDeadlineCloudOperationsApiOrStr
from .enums.target_task_run_status_aws_deadline_cloud_operations_api import (
    TargetTaskRunStatusAwsDeadlineCloudOperationsApiOrStr,
)
from .enums.task_run_status import TaskRunStatusOrStr
from .job_parameter import JobParameter, JobParameterDict


class BatchGetJobItem(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the job."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the job."""

    job_id: str = Field(alias="jobId")
    """The job ID."""

    name: str
    """The name of the job."""

    lifecycle_status: LifecycleStatusAwsDeadlineCloudOperationsApiOrStr = Field(alias="lifecycleStatus")
    """The life cycle status of the job."""

    lifecycle_status_message: str = Field(alias="lifecycleStatusMessage")
    """A message that communicates the status of the life cycle."""

    priority: int
    """The job priority."""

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

    task_run_status: Optional[TaskRunStatusOrStr] = Field(default=UNSET, alias="taskRunStatus")
    """The task run status for the job."""

    target_task_run_status: Optional[TargetTaskRunStatusAwsDeadlineCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="targetTaskRunStatus"
    )
    """The task status to start with on the job."""

    task_run_status_counts: Optional[dict[str, int]] = Field(default=UNSET, alias="taskRunStatusCounts")
    """The number of tasks for each run status for the job."""

    task_failure_retry_count: Optional[int] = Field(default=UNSET, alias="taskFailureRetryCount")
    """The number of times that tasks failed and were retried."""

    storage_profile_id: Optional[str] = Field(default=UNSET, alias="storageProfileId")
    """The storage profile ID associated with the job."""

    max_failed_tasks_count: Optional[int] = Field(default=UNSET, alias="maxFailedTasksCount")
    """The number of task failures before the job stops running and is marked as FAILED."""

    max_retries_per_task: Optional[int] = Field(default=UNSET, alias="maxRetriesPerTask")
    """The maximum number of retries per failed tasks."""

    parameters: Optional[dict[str, JobParameter]] = UNSET
    """The parameters for the job."""

    attachments: Optional[Attachments] = UNSET
    description: Optional[str] = UNSET
    """The description of the job."""

    max_worker_count: Optional[int] = Field(default=UNSET, alias="maxWorkerCount")
    """The maximum number of worker hosts that can concurrently process a job."""

    source_job_id: Optional[str] = Field(default=UNSET, alias="sourceJobId")
    """The job ID for the source job."""


class BatchGetJobItemDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    name: str
    lifecycle_status: LifecycleStatusAwsDeadlineCloudOperationsApiOrStr
    lifecycle_status_message: str
    priority: int
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    task_run_status: NotRequired[TaskRunStatusOrStr]
    target_task_run_status: NotRequired[TargetTaskRunStatusAwsDeadlineCloudOperationsApiOrStr]
    task_run_status_counts: NotRequired[dict[str, int]]
    task_failure_retry_count: NotRequired[int]
    storage_profile_id: NotRequired[str]
    max_failed_tasks_count: NotRequired[int]
    max_retries_per_task: NotRequired[int]
    parameters: NotRequired[dict[str, JobParameterDict]]
    attachments: NotRequired[AttachmentsDict]
    description: NotRequired[str]
    max_worker_count: NotRequired[int]
    source_job_id: NotRequired[str]
