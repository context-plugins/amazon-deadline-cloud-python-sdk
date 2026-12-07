from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .persistent_volume_configuration import PersistentVolumeConfiguration, PersistentVolumeConfigurationDict
from .service_managed_ec2_auto_scaling_configuration import (
    ServiceManagedEc2AutoScalingConfiguration,
    ServiceManagedEc2AutoScalingConfigurationDict,
)
from .service_managed_ec2_instance_capabilities import (
    ServiceManagedEc2InstanceCapabilities,
    ServiceManagedEc2InstanceCapabilitiesDict,
)
from .service_managed_ec2_instance_market_options import (
    ServiceManagedEc2InstanceMarketOptions,
    ServiceManagedEc2InstanceMarketOptionsDict,
)
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class ServiceManagedEc2FleetConfiguration(SdkBaseModel):
    instance_capabilities: ServiceManagedEc2InstanceCapabilities = Field(alias="instanceCapabilities")
    instance_market_options: ServiceManagedEc2InstanceMarketOptions = Field(alias="instanceMarketOptions")
    vpc_configuration: Optional[VpcConfiguration] = Field(default=UNSET, alias="vpcConfiguration")
    storage_profile_id: Optional[str] = Field(default=UNSET, alias="storageProfileId")
    """The storage profile ID for the service managed EC2 fleet."""

    persistent_volume_configuration: Optional[PersistentVolumeConfiguration] = Field(
        default=UNSET, alias="persistentVolumeConfiguration"
    )
    auto_scaling_configuration: Optional[ServiceManagedEc2AutoScalingConfiguration] = Field(
        default=UNSET, alias="autoScalingConfiguration"
    )


class ServiceManagedEc2FleetConfigurationDict(TypedDict):
    instance_capabilities: ServiceManagedEc2InstanceCapabilitiesDict
    instance_market_options: ServiceManagedEc2InstanceMarketOptionsDict
    vpc_configuration: NotRequired[VpcConfigurationDict]
    storage_profile_id: NotRequired[str]
    persistent_volume_configuration: NotRequired[PersistentVolumeConfigurationDict]
    auto_scaling_configuration: NotRequired[ServiceManagedEc2AutoScalingConfigurationDict]
