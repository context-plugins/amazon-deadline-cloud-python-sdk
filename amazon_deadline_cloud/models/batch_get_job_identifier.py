from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetJobIdentifier(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the job."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the job."""

    job_id: str = Field(alias="jobId")
    """The job ID."""


class BatchGetJobIdentifierDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
