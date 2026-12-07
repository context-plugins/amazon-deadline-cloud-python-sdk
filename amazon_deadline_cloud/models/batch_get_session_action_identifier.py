from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetSessionActionIdentifier(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the session action."""

    queue_id: str = Field(alias="queueId")
    """The queue ID of the session action."""

    job_id: str = Field(alias="jobId")
    """The job ID of the session action."""

    session_action_id: str = Field(alias="sessionActionId")
    """The session action ID."""


class BatchGetSessionActionIdentifierDict(TypedDict):
    farm_id: str
    queue_id: str
    job_id: str
    session_action_id: str
