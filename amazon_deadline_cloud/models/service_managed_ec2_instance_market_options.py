from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_aws_deadline_cloud_fleets_api import TypeAwsDeadlineCloudFleetsApiOrStr


class ServiceManagedEc2InstanceMarketOptions(SdkBaseModel):
    type_: TypeAwsDeadlineCloudFleetsApiOrStr = Field(alias="type")
    """The Amazon EC2 instance type."""


class ServiceManagedEc2InstanceMarketOptionsDict(TypedDict):
    type_: TypeAwsDeadlineCloudFleetsApiOrStr
