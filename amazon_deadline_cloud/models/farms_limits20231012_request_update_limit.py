from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FarmsLimits20231012RequestUpdateLimit(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The new display name of the limit. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    description: Optional[str] = UNSET
    """The new description of the limit. This field can store any content. Escape or encode this content before
    displaying it on a webpage or any other system that might interpret the content of this field."""

    max_count: Optional[int] = Field(default=UNSET, alias="maxCount")
    """The maximum number of resources constrained by this limit. When all of the resources are in use, steps that
    require the limit won't be scheduled until the resource is available. If more than the new maximum number is
    currently in use, running jobs finish but no new jobs are started until the number of resources in use is below the
    new maximum number. The maxCount must not be 0. If the value is -1, there is no restriction on the number of
    resources that can be acquired for this limit."""


class FarmsLimits20231012RequestUpdateLimitDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    max_count: NotRequired[int]
