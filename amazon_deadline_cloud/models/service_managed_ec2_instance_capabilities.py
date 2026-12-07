from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accelerator_capabilities import AcceleratorCapabilities, AcceleratorCapabilitiesDict
from .ec2_ebs_volume import Ec2EbsVolume, Ec2EbsVolumeDict
from .enums.cpu_architecture_type_service_managed_ec2_instance_capabilities import (
    CpuArchitectureTypeServiceManagedEc2InstanceCapabilitiesOrStr,
)
from .enums.os_family_service_managed_ec2_instance_capabilities import (
    OsFamilyServiceManagedEc2InstanceCapabilitiesOrStr,
)
from .fleet_amount_capability import FleetAmountCapability, FleetAmountCapabilityDict
from .fleet_attribute_capability import FleetAttributeCapability, FleetAttributeCapabilityDict
from .fleet_software_add_on import FleetSoftwareAddOn, FleetSoftwareAddOnDict
from .memory_mi_b_range import MemoryMiBRange, MemoryMiBRangeDict
from .v_cpu_count_range import VCpuCountRange, VCpuCountRangeDict


class ServiceManagedEc2InstanceCapabilities(SdkBaseModel):
    v_cpu_count: VCpuCountRange = Field(alias="vCpuCount")
    memory_mi_b: MemoryMiBRange = Field(alias="memoryMiB")
    os_family: OsFamilyServiceManagedEc2InstanceCapabilitiesOrStr = Field(alias="osFamily")
    """The operating system (OS) family."""

    cpu_architecture_type: CpuArchitectureTypeServiceManagedEc2InstanceCapabilitiesOrStr = Field(
        alias="cpuArchitectureType"
    )
    """The CPU architecture type."""

    root_ebs_volume: Optional[Ec2EbsVolume] = Field(default=UNSET, alias="rootEbsVolume")
    accelerator_capabilities: Optional[AcceleratorCapabilities] = Field(default=UNSET, alias="acceleratorCapabilities")
    allowed_instance_types: Optional[list[str]] = Field(default=UNSET, alias="allowedInstanceTypes")
    """The allowable Amazon EC2 instance types. If you specify allowedInstanceTypes, you can't specify
    excludedInstanceTypes."""

    excluded_instance_types: Optional[list[str]] = Field(default=UNSET, alias="excludedInstanceTypes")
    """The instance types to exclude from the fleet. If you specify excludedInstanceTypes, you can't specify
    allowedInstanceTypes."""

    custom_amounts: Optional[list[FleetAmountCapability]] = Field(default=UNSET, alias="customAmounts")
    """The custom capability amounts to require for instances in this fleet."""

    custom_attributes: Optional[list[FleetAttributeCapability]] = Field(default=UNSET, alias="customAttributes")
    """The custom capability attributes to require for instances in this fleet."""

    software_add_ons: Optional[list[FleetSoftwareAddOn]] = Field(default=UNSET, alias="softwareAddOns")
    """The software add-ons that the service installs on worker hosts when they launch."""


class ServiceManagedEc2InstanceCapabilitiesDict(TypedDict):
    v_cpu_count: VCpuCountRangeDict
    memory_mi_b: MemoryMiBRangeDict
    os_family: OsFamilyServiceManagedEc2InstanceCapabilitiesOrStr
    cpu_architecture_type: CpuArchitectureTypeServiceManagedEc2InstanceCapabilitiesOrStr
    root_ebs_volume: NotRequired[Ec2EbsVolumeDict]
    accelerator_capabilities: NotRequired[AcceleratorCapabilitiesDict]
    allowed_instance_types: NotRequired[list[str]]
    excluded_instance_types: NotRequired[list[str]]
    custom_amounts: NotRequired[list[FleetAmountCapabilityDict]]
    custom_attributes: NotRequired[list[FleetAttributeCapabilityDict]]
    software_add_ons: NotRequired[list[FleetSoftwareAddOnDict]]
