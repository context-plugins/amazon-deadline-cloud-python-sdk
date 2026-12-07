from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FleetAttributeCapability(SdkBaseModel):
    name: str
    """The name of the fleet attribute capability for the worker."""

    values: list[str]
    """The number of fleet attribute capabilities."""


class FleetAttributeCapabilityDict(TypedDict):
    name: str
    values: list[str]
