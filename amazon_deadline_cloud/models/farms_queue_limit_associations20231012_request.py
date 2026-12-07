from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FarmsQueueLimitAssociations20231012Request(SdkBaseModel):
    queue_id: str = Field(alias="queueId")
    """The unique identifier of the queue to associate with the limit."""

    limit_id: str = Field(alias="limitId")
    """The unique identifier of the limit to associate with the queue."""


class FarmsQueueLimitAssociations20231012RequestDict(TypedDict):
    queue_id: str
    limit_id: str
