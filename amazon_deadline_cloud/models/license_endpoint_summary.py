from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_deadline_cloud_license_endpoints_api import StatusAwsDeadlineCloudLicenseEndpointsApiOrStr


class LicenseEndpointSummary(SdkBaseModel):
    license_endpoint_id: Optional[str] = Field(default=UNSET, alias="licenseEndpointId")
    """The license endpoint ID."""

    status: Optional[StatusAwsDeadlineCloudLicenseEndpointsApiOrStr] = UNSET
    """The status of the license endpoint."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The status message of the license endpoint."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The VPC (virtual private cloud) ID associated with the license endpoint."""


class LicenseEndpointSummaryDict(TypedDict):
    license_endpoint_id: NotRequired[str]
    status: NotRequired[StatusAwsDeadlineCloudLicenseEndpointsApiOrStr]
    status_message: NotRequired[str]
    vpc_id: NotRequired[str]
