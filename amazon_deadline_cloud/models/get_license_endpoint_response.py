from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_deadline_cloud_license_endpoints_api import StatusAwsDeadlineCloudLicenseEndpointsApiOrStr


class GetLicenseEndpointResponse(SdkBaseModel):
    license_endpoint_id: str = Field(alias="licenseEndpointId")
    """The license endpoint ID."""

    status: StatusAwsDeadlineCloudLicenseEndpointsApiOrStr
    """The status of the license endpoint."""

    status_message: str = Field(alias="statusMessage")
    """The status message of the license endpoint."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The VPC (virtual private cloud) ID associated with the license endpoint."""

    dns_name: Optional[str] = Field(default=UNSET, alias="dnsName")
    """The DNS name."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The subnet IDs."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The security group IDs for the license endpoint."""


class GetLicenseEndpointResponseDict(TypedDict):
    license_endpoint_id: str
    status: StatusAwsDeadlineCloudLicenseEndpointsApiOrStr
    status_message: str
    vpc_id: NotRequired[str]
    dns_name: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
