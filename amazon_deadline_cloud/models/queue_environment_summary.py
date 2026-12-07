from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QueueEnvironmentSummary(SdkBaseModel):
    queue_environment_id: str = Field(alias="queueEnvironmentId")
    """The queue environment ID."""

    name: str
    """The name of the queue environment."""

    priority: int
    """The queue environment's priority."""


class QueueEnvironmentSummaryDict(TypedDict):
    queue_environment_id: str
    name: str
    priority: int
