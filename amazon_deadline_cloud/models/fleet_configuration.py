from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_managed_fleet_configuration import (
    CustomerManagedFleetConfiguration,
    CustomerManagedFleetConfigurationDict,
)
from .service_managed_ec2_fleet_configuration import (
    ServiceManagedEc2FleetConfiguration,
    ServiceManagedEc2FleetConfigurationDict,
)


class FleetConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    customer_managed: Optional[CustomerManagedFleetConfiguration] = Field(default=UNSET, alias="customerManaged")
    service_managed_ec2: Optional[ServiceManagedEc2FleetConfiguration] = Field(default=UNSET, alias="serviceManagedEc2")


class FleetConfigurationDict(TypedDict):
    customer_managed: NotRequired[CustomerManagedFleetConfigurationDict]
    service_managed_ec2: NotRequired[ServiceManagedEc2FleetConfigurationDict]
