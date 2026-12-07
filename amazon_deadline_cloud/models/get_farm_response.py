from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetFarmResponse(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The farm ID of the farm to get."""

    display_name: str = Field(alias="displayName")
    """The display name of the farm. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key used on the farm."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time the resource was created."""

    created_by: str = Field(alias="createdBy")
    """The user or system that created this resource."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the resource was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user or system that updated this resource."""

    description: Optional[str] = UNSET
    """The description of the farm. This field can store any content. Escape or encode this content before displaying it
    on a webpage or any other system that might interpret the content of this field."""

    cost_scale_factor: float = Field(alias="costScaleFactor")
    """A multiplier applied to the farm's calculated costs for usage data and budget tracking. A value less than 1
    represents a discount, a value greater than 1 represents a premium, and a value of 1 represents no adjustment."""


class GetFarmResponseDict(TypedDict):
    farm_id: str
    display_name: str
    kms_key_arn: NotRequired[str]
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    description: NotRequired[str]
    cost_scale_factor: float
