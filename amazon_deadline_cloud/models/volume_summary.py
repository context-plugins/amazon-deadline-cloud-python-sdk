from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr


class VolumeSummary(SdkBaseModel):
    volume_id: str = Field(alias="volumeId")
    """The volume ID."""

    farm_id: str = Field(alias="farmId")
    """The farm ID of the farm that contains the fleet."""

    fleet_id: str = Field(alias="fleetId")
    """The fleet ID of the fleet that contains the volume."""

    state: StateOrStr
    """The state of the volume."""

    size_gi_b: int = Field(alias="sizeGiB")
    """The volume size in GiB."""

    availability_zone_id: str = Field(alias="availabilityZoneId")
    """The Availability Zone ID of the volume."""

    attached_worker_id: Optional[str] = Field(default=UNSET, alias="attachedWorkerId")
    """The worker ID of the worker the volume is attached to."""


class VolumeSummaryDict(TypedDict):
    volume_id: str
    farm_id: str
    fleet_id: str
    state: StateOrStr
    size_gi_b: int
    availability_zone_id: str
    attached_worker_id: NotRequired[str]
