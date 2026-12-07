from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetLimitResponse(SdkBaseModel):
    farm_id: str = Field(alias="farmId")
    """The unique identifier of the farm that contains the limit."""

    limit_id: str = Field(alias="limitId")
    """The unique identifier of the limit."""

    current_count: int = Field(alias="currentCount")
    """The number of resources from the limit that are being used by jobs. The result is delayed and may not be the
    count at the time that you called the operation."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The Unix timestamp of the date and time that the limit was created."""

    created_by: str = Field(alias="createdBy")
    """The user identifier of the person that created the limit."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp of the date and time that the limit was last updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user identifier of the person that last updated the limit."""

    display_name: str = Field(alias="displayName")
    """The display name of the limit. This field can store any content. Escape or encode this content before displaying
    it on a webpage or any other system that might interpret the content of this field."""

    amount_requirement_name: str = Field(alias="amountRequirementName")
    """The value that you specify as the name in the amounts field of the hostRequirements in a step of a job template
    to declare the limit requirement."""

    max_count: int = Field(alias="maxCount")
    """The maximum number of resources constrained by this limit. When all of the resources are in use, steps that
    require the limit won't be scheduled until the resource is available. The maxValue must not be 0. If the value is
    -1, there is no restriction on the number of resources that can be acquired for this limit."""

    description: Optional[str] = UNSET
    """The description of the limit that helps identify what the limit is used for. This field can store any content.
    Escape or encode this content before displaying it on a webpage or any other system that might interpret the content
    of this field."""


class GetLimitResponseDict(TypedDict):
    farm_id: str
    limit_id: str
    current_count: int
    created_at: RFC3339DateTime
    created_by: str
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    display_name: str
    amount_requirement_name: str
    max_count: int
    description: NotRequired[str]
