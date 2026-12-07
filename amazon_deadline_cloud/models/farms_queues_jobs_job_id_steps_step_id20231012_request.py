from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.target_task_run_status_farms_queues_jobs_job_id_steps_step_id20231012_request import (
    TargetTaskRunStatusFarmsQueuesJobsJobIdStepsStepId20231012RequestOrStr,
)


class FarmsQueuesJobsJobIdStepsStepId20231012Request(SdkBaseModel):
    target_task_run_status: TargetTaskRunStatusFarmsQueuesJobsJobIdStepsStepId20231012RequestOrStr = Field(
        alias="targetTaskRunStatus"
    )
    """The task status to update the step's tasks to."""


class FarmsQueuesJobsJobIdStepsStepId20231012RequestDict(TypedDict):
    target_task_run_status: TargetTaskRunStatusFarmsQueuesJobsJobIdStepsStepId20231012RequestOrStr
