from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachments import Attachments, AttachmentsDict
from .enums.target_task_run_status_farms_queues_jobs20231012_request import (
    TargetTaskRunStatusFarmsQueuesJobs20231012RequestOrStr,
)
from .enums.template_type_aws_deadline_cloud_jobs_api import TemplateTypeAwsDeadlineCloudJobsApiOrStr
from .job_parameter import JobParameter, JobParameterDict


class FarmsQueuesJobs20231012Request(SdkBaseModel):
    template: Optional[str] = UNSET
    """The job template to use for this job."""

    template_type: Optional[TemplateTypeAwsDeadlineCloudJobsApiOrStr] = Field(default=UNSET, alias="templateType")
    """The file type for the job template."""

    priority: int
    """The priority of the job. The highest priority (first scheduled) is 100. When two jobs have the same priority, the
    oldest job is scheduled first."""

    parameters: Optional[dict[str, JobParameter]] = UNSET
    """The parameters for the job."""

    attachments: Optional[Attachments] = UNSET
    storage_profile_id: Optional[str] = Field(default=UNSET, alias="storageProfileId")
    """The storage profile ID for the storage profile to connect to the job."""

    target_task_run_status: Optional[TargetTaskRunStatusFarmsQueuesJobs20231012RequestOrStr] = Field(
        default=UNSET, alias="targetTaskRunStatus"
    )
    """The initial job status when it is created. Jobs that are created with a SUSPENDED status will not run until
    manually requeued."""

    max_failed_tasks_count: Optional[int] = Field(default=UNSET, alias="maxFailedTasksCount")
    """The number of task failures before the job stops running and is marked as FAILED."""

    max_retries_per_task: Optional[int] = Field(default=UNSET, alias="maxRetriesPerTask")
    """The maximum number of retries for each task."""

    max_worker_count: Optional[int] = Field(default=UNSET, alias="maxWorkerCount")
    """The maximum number of worker hosts that can concurrently process a job. When the maxWorkerCount is reached, no
    more workers will be assigned to process the job, even if the fleets assigned to the job's queue has available
    workers. You can't set the maxWorkerCount to 0. If you set it to -1, there is no maximum number of workers. If you
    don't specify the maxWorkerCount, Deadline Cloud won't throttle the number of workers used to process the job."""

    source_job_id: Optional[str] = Field(default=UNSET, alias="sourceJobId")
    """The job ID for the source job."""

    name_override: Optional[str] = Field(default=UNSET, alias="nameOverride")
    """A custom name to override the job name derived from the job template."""

    description_override: Optional[str] = Field(default=UNSET, alias="descriptionOverride")
    """A custom description to override the job description derived from the job template."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to add to your job. Each tag consists of a tag key and a tag value. Tag keys and values are both
    required, but tag values can be empty strings."""


class FarmsQueuesJobs20231012RequestDict(TypedDict):
    template: NotRequired[str]
    template_type: NotRequired[TemplateTypeAwsDeadlineCloudJobsApiOrStr]
    priority: int
    parameters: NotRequired[dict[str, JobParameterDict]]
    attachments: NotRequired[AttachmentsDict]
    storage_profile_id: NotRequired[str]
    target_task_run_status: NotRequired[TargetTaskRunStatusFarmsQueuesJobs20231012RequestOrStr]
    max_failed_tasks_count: NotRequired[int]
    max_retries_per_task: NotRequired[int]
    max_worker_count: NotRequired[int]
    source_job_id: NotRequired[str]
    name_override: NotRequired[str]
    description_override: NotRequired[str]
    tags: NotRequired[dict[str, str]]
