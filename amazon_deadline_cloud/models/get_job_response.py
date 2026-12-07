from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attachments import Attachments, AttachmentsDict
from .enums.lifecycle_status import LifecycleStatusOrStr
from .enums.target_task_run_status import TargetTaskRunStatusOrStr
from .enums.task_run_status import TaskRunStatusOrStr
from .job_parameter import JobParameter, JobParameterDict


class GetJobResponse(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    name: str
    """The name of the job."""

    lifecycle_status: LifecycleStatusOrStr = Field(alias="lifecycleStatus")
    """The life cycle status for the job."""

    lifecycle_status_message: str = Field(alias="lifecycleStatusMessage")
    """A message that communicates the status of the life cycle for the job."""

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

    target_task_run_status: Optional[TargetTaskRunStatusOrStr] = Field(default=UNSET, alias="targetTaskRunStatus")
    """The task status with which the job started."""

    task_run_status_counts: Optional[dict[str, int]] = Field(default=UNSET, alias="taskRunStatusCounts")
    """The number of tasks running on the job."""

    task_failure_retry_count: Optional[int] = Field(default=UNSET, alias="taskFailureRetryCount")
    """The total number of times tasks from the job failed and were retried."""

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
    """The description of the job. This field can store any content. Escape or encode this content before displaying it
    on a webpage or any other system that might interpret the content of this field."""

    max_worker_count: Optional[int] = Field(default=UNSET, alias="maxWorkerCount")
    """The maximum number of worker hosts that can concurrently process a job. When the maxWorkerCount is reached, no
    more workers will be assigned to process the job, even if the fleets assigned to the job's queue has available
    workers. If you don't set the maxWorkerCount when you create a job, this value is not returned in the response."""

    source_job_id: Optional[str] = Field(default=UNSET, alias="sourceJobId")
    """The job ID for the source job."""


class GetJobResponseDict(TypedDict):
    job_id: str
    name: str
    lifecycle_status: LifecycleStatusOrStr
    lifecycle_status_message: str
    priority: int
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    task_run_status: NotRequired[TaskRunStatusOrStr]
    target_task_run_status: NotRequired[TargetTaskRunStatusOrStr]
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
