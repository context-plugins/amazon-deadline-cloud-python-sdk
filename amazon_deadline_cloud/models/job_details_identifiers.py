from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JobDetailsIdentifiers(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""


class JobDetailsIdentifiersDict(TypedDict):
    job_id: str
