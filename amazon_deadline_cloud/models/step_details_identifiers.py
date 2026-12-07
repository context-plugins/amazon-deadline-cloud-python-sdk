from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StepDetailsIdentifiers(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    step_id: str = Field(alias="stepId")
    """The step ID."""


class StepDetailsIdentifiersDict(TypedDict):
    job_id: str
    step_id: str
