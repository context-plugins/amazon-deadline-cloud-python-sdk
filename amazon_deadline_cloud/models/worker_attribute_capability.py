from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkerAttributeCapability(SdkBaseModel):
    name: str
    """The name of the worker attribute capability."""

    values: list[str]
    """The values of the worker amount capability."""


class WorkerAttributeCapabilityDict(TypedDict):
    name: str
    values: list[str]
