from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcquiredLimit(SdkBaseModel):
    limit_id: str = Field(alias="limitId")
    """The unique identifier of the limit."""

    count: int
    """The number of limit resources used."""


class AcquiredLimitDict(TypedDict):
    limit_id: str
    count: int
