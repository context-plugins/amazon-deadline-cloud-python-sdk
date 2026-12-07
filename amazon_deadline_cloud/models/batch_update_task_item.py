from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.target_run_status import TargetRunStatusOrStr


class BatchUpdateTaskItem(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the task to update."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the task to update."""

    job_id: str = Field(alias="jobId")
    """The job ID of the task to update."""

    step_id: str = Field(alias="stepId")
    """The step ID of the task to update."""

    task_id: str = Field(alias="taskId")
    """The task ID of the task to update."""

    target_run_status: TargetRunStatusOrStr = Field(alias="targetRunStatus")
    """The run status with which to start the task."""


class BatchUpdateTaskItemDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    step_id: str
    task_id: str
    target_run_status: TargetRunStatusOrStr
