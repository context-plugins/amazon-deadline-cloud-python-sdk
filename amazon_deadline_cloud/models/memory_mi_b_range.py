from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryMiBRange(SdkBaseModel):
    min: int
    """The minimum amount of memory (in MiB)."""

    max: Optional[int] = UNSET
    """The maximum amount of memory (in MiB)."""


class MemoryMiBRangeDict(TypedDict):
    min: int
    max: NotRequired[int]
