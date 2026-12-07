from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Farms20231012Request(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """The display name of the farm. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The description of the farm. This field can store any content. Escape or encode this content before displaying it
    on a webpage or any other system that might interpret the content of this field."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key to use on the farm."""

    cost_scale_factor: Optional[float] = Field(default=UNSET, alias="costScaleFactor")
    """A multiplier applied to the farm's calculated costs for usage data and budget tracking. A value less than 1
    represents a discount, a value greater than 1 represents a premium, and a value of 1 represents no adjustment. The
    default value is 1."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to add to your farm. Each tag consists of a tag key and a tag value. Tag keys and values are both
    required, but tag values can be empty strings."""


class Farms20231012RequestDict(TypedDict):
    display_name: str
    description: NotRequired[str]
    kms_key_arn: NotRequired[str]
    cost_scale_factor: NotRequired[float]
    tags: NotRequired[dict[str, str]]
