from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepAttributeCapability(SdkBaseModel):
    name: str
    """The name of the step attribute."""

    any_of: Optional[list[str]] = Field(default=UNSET, alias="anyOf")
    """Requires any of the step attributes in a given list."""

    all_of: Optional[list[str]] = Field(default=UNSET, alias="allOf")
    """Requires all of the step attribute values."""


class StepAttributeCapabilityDict(TypedDict):
    name: str
    any_of: NotRequired[list[str]]
    all_of: NotRequired[list[str]]
