from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceleratorTotalMemoryMiBRange(SdkBaseModel):
    min: int
    """The minimum amount of memory to use for the accelerator, measured in MiB."""

    max: Optional[int] = UNSET
    """The maximum amount of memory to use for the accelerator, measured in MiB."""


class AcceleratorTotalMemoryMiBRangeDict(TypedDict):
    min: int
    max: NotRequired[int]
