from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accelerator_count_range import AcceleratorCountRange, AcceleratorCountRangeDict
from .accelerator_total_memory_mi_b_range import AcceleratorTotalMemoryMiBRange, AcceleratorTotalMemoryMiBRangeDict
from .enums.accelerator_type import AcceleratorTypeOrStr
from .enums.cpu_architecture_type import CpuArchitectureTypeOrStr
from .enums.os_family import OsFamilyOrStr
from .fleet_amount_capability import FleetAmountCapability, FleetAmountCapabilityDict
from .fleet_attribute_capability import FleetAttributeCapability, FleetAttributeCapabilityDict
from .memory_mi_b_range import MemoryMiBRange, MemoryMiBRangeDict
from .v_cpu_count_range import VCpuCountRange, VCpuCountRangeDict


class CustomerManagedWorkerCapabilities(SdkBaseModel):
    v_cpu_count: VCpuCountRange = Field(alias="vCpuCount")
    memory_mi_b: MemoryMiBRange = Field(alias="memoryMiB")
    accelerator_types: Optional[list[AcceleratorTypeOrStr]] = Field(default=UNSET, alias="acceleratorTypes")
    """The accelerator types for the customer managed worker capabilities."""

    accelerator_count: Optional[AcceleratorCountRange] = Field(default=UNSET, alias="acceleratorCount")
    accelerator_total_memory_mi_b: Optional[AcceleratorTotalMemoryMiBRange] = Field(
        default=UNSET, alias="acceleratorTotalMemoryMiB"
    )
    os_family: OsFamilyOrStr = Field(alias="osFamily")
    """The operating system (OS) family."""

    cpu_architecture_type: CpuArchitectureTypeOrStr = Field(alias="cpuArchitectureType")
    """The CPU architecture type for the customer managed worker capabilities."""

    custom_amounts: Optional[list[FleetAmountCapability]] = Field(default=UNSET, alias="customAmounts")
    """Custom requirement ranges for customer managed worker capabilities."""

    custom_attributes: Optional[list[FleetAttributeCapability]] = Field(default=UNSET, alias="customAttributes")
    """Custom attributes for the customer manged worker capabilities."""


class CustomerManagedWorkerCapabilitiesDict(TypedDict):
    v_cpu_count: VCpuCountRangeDict
    memory_mi_b: MemoryMiBRangeDict
    accelerator_types: NotRequired[list[AcceleratorTypeOrStr]]
    accelerator_count: NotRequired[AcceleratorCountRangeDict]
    accelerator_total_memory_mi_b: NotRequired[AcceleratorTotalMemoryMiBRangeDict]
    os_family: OsFamilyOrStr
    cpu_architecture_type: CpuArchitectureTypeOrStr
    custom_amounts: NotRequired[list[FleetAmountCapabilityDict]]
    custom_attributes: NotRequired[list[FleetAttributeCapabilityDict]]
