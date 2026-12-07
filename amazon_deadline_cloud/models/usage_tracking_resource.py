from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsageTrackingResource(SdkBaseModel):
    """Exactly one member is set."""

    queue_id: Optional[str] = Field(default=UNSET, alias="queueId")
    """The queue ID."""


class UsageTrackingResourceDict(TypedDict):
    queue_id: NotRequired[str]
