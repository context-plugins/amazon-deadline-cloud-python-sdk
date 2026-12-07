from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetTaskIdentifier(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the task."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the task."""

    job_id: str = Field(alias="jobId")
    """The job ID of the task."""

    step_id: str = Field(alias="stepId")
    """The step ID of the task."""

    task_id: str = Field(alias="taskId")
    """The task ID."""


class BatchGetTaskIdentifierDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    step_id: str
    task_id: str
