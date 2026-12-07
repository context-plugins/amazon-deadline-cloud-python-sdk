from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_managed_auto_scaling_configuration import (
    CustomerManagedAutoScalingConfiguration,
    CustomerManagedAutoScalingConfigurationDict,
)
from .customer_managed_worker_capabilities import (
    CustomerManagedWorkerCapabilities,
    CustomerManagedWorkerCapabilitiesDict,
)
from .enums.mode import ModeOrStr
from .enums.tag_propagation_mode import TagPropagationModeOrStr


class CustomerManagedFleetConfiguration(SdkBaseModel):
    mode: ModeOrStr
    """The Auto Scaling mode for the customer managed fleet."""

    auto_scaling_configuration: Optional[CustomerManagedAutoScalingConfiguration] = Field(
        default=UNSET, alias="autoScalingConfiguration"
    )
    worker_capabilities: CustomerManagedWorkerCapabilities = Field(alias="workerCapabilities")
    storage_profile_id: Optional[str] = Field(default=UNSET, alias="storageProfileId")
    """The storage profile ID for the customer managed fleet."""

    tag_propagation_mode: Optional[TagPropagationModeOrStr] = Field(default=UNSET, alias="tagPropagationMode")
    """The tag propagation mode for the customer managed fleet."""


class CustomerManagedFleetConfigurationDict(TypedDict):
    mode: ModeOrStr
    auto_scaling_configuration: NotRequired[CustomerManagedAutoScalingConfigurationDict]
    worker_capabilities: CustomerManagedWorkerCapabilitiesDict
    storage_profile_id: NotRequired[str]
    tag_propagation_mode: NotRequired[TagPropagationModeOrStr]
