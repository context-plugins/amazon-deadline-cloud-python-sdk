from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FarmsQueueFleetAssociations20231012Request(SdkBaseModel):
    queue_id: str = Field(alias="queueId")
    """The queue ID."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID."""


class FarmsQueueFleetAssociations20231012RequestDict(TypedDict):
    queue_id: str
    fleet_id: str
