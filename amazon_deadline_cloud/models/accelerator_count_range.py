from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceleratorCountRange(SdkBaseModel):
    min: int
    """The minimum number of GPU accelerators in the worker host."""

    max: Optional[int] = UNSET
    """The maximum number of GPU accelerators in the worker host."""


class AcceleratorCountRangeDict(TypedDict):
    min: int
    max: NotRequired[int]
