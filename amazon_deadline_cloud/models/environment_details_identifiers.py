from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnvironmentDetailsIdentifiers(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job ID."""

    environment_id: str = Field(alias="environmentId")
    """The environment ID."""


class EnvironmentDetailsIdentifiersDict(TypedDict):
    job_id: str
    environment_id: str
