from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetSessionIdentifier(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the session."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the session."""

    job_id: str = Field(alias="jobId")
    """The job ID of the session."""

    session_id: str = Field(alias="sessionId")
    """The session ID."""


class BatchGetSessionIdentifierDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    session_id: str
