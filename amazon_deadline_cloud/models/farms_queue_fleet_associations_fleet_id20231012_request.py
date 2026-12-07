from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_farms_queue_fleet_associations_fleet_id20231012_request import (
    StatusFarmsQueueFleetAssociationsFleetId20231012RequestOrStr,
)


class FarmsQueueFleetAssociationsFleetId20231012Request(SdkBaseModel):
    status: StatusFarmsQueueFleetAssociationsFleetId20231012RequestOrStr
    """The status to update."""


class FarmsQueueFleetAssociationsFleetId20231012RequestDict(TypedDict):
    status: StatusFarmsQueueFleetAssociationsFleetId20231012RequestOrStr
