from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseEndpoints20231012Request(SdkBaseModel):
    vpc_id: str = Field(alias="vpcId")
    """The VPC (virtual private cloud) ID to use with the license endpoint."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The subnet IDs."""

    security_group_ids: list[str] = Field(alias="securityGroupIds")
    """The security group IDs."""

    tags: Optional[dict[str, str]] = UNSET
    """Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be
    empty strings."""


class LicenseEndpoints20231012RequestDict(TypedDict):
    vpc_id: str
    subnet_ids: list[str]
    security_group_ids: list[str]
    tags: NotRequired[dict[str, str]]
