from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VCpuCountRange(SdkBaseModel):
    min: int
    """The minimum amount of vCPU."""

    max: Optional[int] = UNSET
    """The maximum amount of vCPU."""


class VCpuCountRangeDict(TypedDict):
    min: int
    max: NotRequired[int]
