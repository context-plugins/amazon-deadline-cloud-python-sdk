from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateQueueResponse(SdkBaseModel):
    queue_id: str = Field(alias="queueId")
    """The queue ID."""


class CreateQueueResponseDict(TypedDict):
    queue_id: str
