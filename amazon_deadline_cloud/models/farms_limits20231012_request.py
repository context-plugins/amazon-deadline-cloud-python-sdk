from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FarmsLimits20231012Request(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """The display name of the limit. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    amount_requirement_name: str = Field(alias="amountRequirementName")
    """The value that you specify as the name in the amounts field of the hostRequirements in a step of a job template
    to declare the limit requirement."""

    max_count: int = Field(alias="maxCount")
    """The maximum number of resources constrained by this limit. When all of the resources are in use, steps that
    require the limit won't be scheduled until the resource is available. The maxCount must not be 0. If the value is
    -1, there is no restriction on the number of resources that can be acquired for this limit."""

    description: Optional[str] = UNSET
    """A description of the limit. A description helps you identify the purpose of the limit. This field can store any
    content. Escape or encode this content before displaying it on a webpage or any other system that might interpret
    the content of this field."""


class FarmsLimits20231012RequestDict(TypedDict):
    display_name: str
    amount_requirement_name: str
    max_count: int
    description: NotRequired[str]
