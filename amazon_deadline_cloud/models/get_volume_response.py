from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr


class GetVolumeResponse(SdkBaseModel):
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

    volume_type: Literal["gp3"] = Field(default="gp3", alias="volumeType")
    """The EBS volume type."""

    iops: Optional[int] = UNSET
    """The IOPS of the volume."""

    throughput_mi_b: Optional[int] = Field(default=UNSET, alias="throughputMiB")
    """The throughput of the volume in MiB."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    last_assigned_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAssignedAt")
    """The date and time the volume was last assigned to a worker."""

    last_released_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastReleasedAt")
    """The date and time the volume was last released from a worker."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    """The date and time the volume expires and will be deleted."""


class GetVolumeResponseDict(TypedDict):
    volume_id: str
    farm_id: str
    fleet_id: str
    state: StateOrStr
    size_gi_b: int
    availability_zone_id: str
    attached_worker_id: NotRequired[str]
    volume_type: Literal["gp3"]
    iops: NotRequired[int]
    throughput_mi_b: NotRequired[int]
    created_at: RFC3339DateTime
    last_assigned_at: NotRequired[RFC3339DateTime]
    last_released_at: NotRequired[RFC3339DateTime]
    expires_at: NotRequired[RFC3339DateTime]
