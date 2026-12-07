from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.code import CodeOrStr


class StepDetailsError(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    step_id: str = Field(alias="stepId")
    """The step ID."""

    code: CodeOrStr
    """The error code."""

    message: str
    """The error message detailing the error's cause."""


class StepDetailsErrorDict(TypedDict):
    job_id: str
    step_id: str
    code: CodeOrStr
    message: str
