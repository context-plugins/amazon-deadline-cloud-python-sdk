from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_amount_capability import FleetAmountCapability, FleetAmountCapabilityDict
from .fleet_attribute_capability import FleetAttributeCapability, FleetAttributeCapabilityDict


class FleetCapabilities(SdkBaseModel):
    amounts: Optional[list[FleetAmountCapability]] = UNSET
    """Amount capabilities of the fleet."""

    attributes: Optional[list[FleetAttributeCapability]] = UNSET
    """Attribute capabilities of the fleet."""


class FleetCapabilitiesDict(TypedDict):
    amounts: NotRequired[list[FleetAmountCapabilityDict]]
    attributes: NotRequired[list[FleetAttributeCapabilityDict]]
