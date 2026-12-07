from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FleetAmountCapability(SdkBaseModel):
    name: str
    """The name of the fleet capability."""

    min: float
    """The minimum amount of fleet worker capability."""

    max: Optional[float] = UNSET
    """The maximum amount of the fleet worker capability."""


class FleetAmountCapabilityDict(TypedDict):
    name: str
    min: float
    max: NotRequired[float]
