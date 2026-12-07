from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateQueueEnvironmentResponse(SdkBaseModel):
    queue_environment_id: str = Field(alias="queueEnvironmentId")
    """The queue environment ID."""


class CreateQueueEnvironmentResponseDict(TypedDict):
    queue_environment_id: str
