from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dependency_counts import DependencyCounts, DependencyCountsDict
from .enums.lifecycle_status_batch_get_step_item import LifecycleStatusBatchGetStepItemOrStr
from .enums.target_task_run_status import TargetTaskRunStatusOrStr
from .enums.task_run_status import TaskRunStatusOrStr
from .parameter_space import ParameterSpace, ParameterSpaceDict
from .step_required_capabilities import StepRequiredCapabilities, StepRequiredCapabilitiesDict


class GetStepResponse(SdkBaseModel):
    step_id: str = Field(alias="stepId")
    """The step ID."""

    name: str
    """The name of the step."""

    lifecycle_status: LifecycleStatusBatchGetStepItemOrStr = Field(alias="lifecycleStatus")
    """The life cycle status of the step."""

    lifecycle_status_message: Optional[str] = Field(default=UNSET, alias="lifecycleStatusMessage")
    """A message that describes the lifecycle status of the step."""

    task_run_status: TaskRunStatusOrStr = Field(alias="taskRunStatus")
    """The task run status for the job."""

    task_run_status_counts: dict[str, int] = Field(alias="taskRunStatusCounts")
    """The number of tasks running on the job."""

    task_failure_retry_count: Optional[int] = Field(default=UNSET, alias="taskFailureRetryCount")
    """The total number of times tasks from the step failed and were retried."""

    target_task_run_status: Optional[TargetTaskRunStatusOrStr] = Field(default=UNSET, alias="targetTaskRunStatus")
    """The task status with which the job started."""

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
    required_capabilities: Optional[StepRequiredCapabilities] = Field(default=UNSET, alias="requiredCapabilities")
    parameter_space: Optional[ParameterSpace] = Field(default=UNSET, alias="parameterSpace")
    description: Optional[str] = UNSET
    """The description of the step. This field can store any content. Escape or encode this content before displaying it
    on a webpage or any other system that might interpret the content of this field."""


class GetStepResponseDict(TypedDict):
    step_id: str
    name: str
    lifecycle_status: LifecycleStatusBatchGetStepItemOrStr
    lifecycle_status_message: NotRequired[str]
    task_run_status: TaskRunStatusOrStr
    task_run_status_counts: dict[str, int]
    task_failure_retry_count: NotRequired[int]
    target_task_run_status: NotRequired[TargetTaskRunStatusOrStr]
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    dependency_counts: NotRequired[DependencyCountsDict]
    required_capabilities: NotRequired[StepRequiredCapabilitiesDict]
    parameter_space: NotRequired[ParameterSpaceDict]
    description: NotRequired[str]
