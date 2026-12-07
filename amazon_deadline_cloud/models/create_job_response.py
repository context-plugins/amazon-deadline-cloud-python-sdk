from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateJobResponse(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""


class CreateJobResponseDict(TypedDict):
    job_id: str
