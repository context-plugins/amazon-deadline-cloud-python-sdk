from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Stats(SdkBaseModel):
    min: Optional[float] = UNSET
    """The minimum of the usage statistics."""

    max: Optional[float] = UNSET
    """The maximum among the usage statistics."""

    avg: Optional[float] = UNSET
    """The average of the usage statistics."""

    sum: Optional[float] = UNSET
    """The sum of the usage statistics."""


class StatsDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
    avg: NotRequired[float]
    sum: NotRequired[float]
