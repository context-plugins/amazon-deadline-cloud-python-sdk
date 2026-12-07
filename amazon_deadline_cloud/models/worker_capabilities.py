from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .worker_amount_capability import WorkerAmountCapability, WorkerAmountCapabilityDict
from .worker_attribute_capability import WorkerAttributeCapability, WorkerAttributeCapabilityDict


class WorkerCapabilities(SdkBaseModel):
    amounts: list[WorkerAmountCapability]
    """The worker capabilities amounts on a list of worker capabilities."""

    attributes: list[WorkerAttributeCapability]
    """The worker attribute capabilities in the list of attribute capabilities."""


class WorkerCapabilitiesDict(TypedDict):
    amounts: list[WorkerAmountCapabilityDict]
    attributes: list[WorkerAttributeCapabilityDict]
