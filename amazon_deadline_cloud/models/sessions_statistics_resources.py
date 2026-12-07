from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionsStatisticsResources(SdkBaseModel):
    """Exactly one member is set."""

    queue_ids: Optional[list[str]] = Field(default=UNSET, alias="queueIds")
    """One to 10 queue IDs that specify the queues to return statistics for. If you specify the queueIds field, you
    can't specify the fleetIds field."""

    fleet_ids: Optional[list[str]] = Field(default=UNSET, alias="fleetIds")
    """One to 10 fleet IDs that specify the fleets to return statistics for. If you specify the fleetIds field, you
    can't specify the queueIds field."""


class SessionsStatisticsResourcesDict(TypedDict):
    queue_ids: NotRequired[list[str]]
    fleet_ids: NotRequired[list[str]]
