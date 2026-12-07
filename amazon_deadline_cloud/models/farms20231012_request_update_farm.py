from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Farms20231012RequestUpdateFarm(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the farm to update. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The description of the farm to update. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    cost_scale_factor: Optional[float] = Field(default=UNSET, alias="costScaleFactor")
    """A multiplier applied to the farm's calculated costs for usage data and budget tracking. A value less than 1
    represents a discount, a value greater than 1 represents a premium, and a value of 1 represents no adjustment."""


class Farms20231012RequestUpdateFarmDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    cost_scale_factor: NotRequired[float]
