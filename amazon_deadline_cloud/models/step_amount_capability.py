from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepAmountCapability(SdkBaseModel):
    name: str
    """The name of the step."""

    min: Optional[float] = UNSET
    """The minimum amount."""

    max: Optional[float] = UNSET
    """The maximum amount."""

    value: Optional[float] = UNSET
    """The amount value."""


class StepAmountCapabilityDict(TypedDict):
    name: str
    min: NotRequired[float]
    max: NotRequired[float]
    value: NotRequired[float]
