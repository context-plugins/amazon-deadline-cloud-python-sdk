from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetStepIdentifier(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the step."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the step."""

    job_id: str = Field(alias="jobId")
    """The job ID of the step."""

    step_id: str = Field(alias="stepId")
    """The step ID."""


class BatchGetStepIdentifierDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    step_id: str
