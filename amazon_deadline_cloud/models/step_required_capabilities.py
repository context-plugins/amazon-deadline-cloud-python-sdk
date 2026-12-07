from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .step_amount_capability import StepAmountCapability, StepAmountCapabilityDict
from .step_attribute_capability import StepAttributeCapability, StepAttributeCapabilityDict


class StepRequiredCapabilities(SdkBaseModel):
    attributes: list[StepAttributeCapability]
    """The capability attributes that the step requires."""

    amounts: list[StepAmountCapability]
    """The capability amounts that the step requires."""


class StepRequiredCapabilitiesDict(TypedDict):
    attributes: list[StepAttributeCapabilityDict]
    amounts: list[StepAmountCapabilityDict]
