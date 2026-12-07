from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkerAmountCapability(SdkBaseModel):
    name: str
    """The name of the worker amount capability."""

    value: float
    """The value of the worker amount capability."""


class WorkerAmountCapabilityDict(TypedDict):
    name: str
    value: float
