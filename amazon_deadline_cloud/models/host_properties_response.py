from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_addresses import IpAddresses, IpAddressesDict


class HostPropertiesResponse(SdkBaseModel):
    ip_addresses: Optional[IpAddresses] = Field(default=UNSET, alias="ipAddresses")
    host_name: Optional[str] = Field(default=UNSET, alias="hostName")
    """The host name."""

    ec2_instance_arn: Optional[str] = Field(default=UNSET, alias="ec2InstanceArn")
    """The ARN of the host EC2 instance."""

    ec2_instance_type: Optional[str] = Field(default=UNSET, alias="ec2InstanceType")
    """The instance type of the host EC2 instance."""


class HostPropertiesResponseDict(TypedDict):
    ip_addresses: NotRequired[IpAddressesDict]
    host_name: NotRequired[str]
    ec2_instance_arn: NotRequired[str]
    ec2_instance_type: NotRequired[str]
