from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accelerator_count_range import AcceleratorCountRange, AcceleratorCountRangeDict
from .accelerator_selection import AcceleratorSelection, AcceleratorSelectionDict


class AcceleratorCapabilities(SdkBaseModel):
    selections: list[AcceleratorSelection]
    """A list of accelerator capabilities requested for this fleet. Only Amazon Elastic Compute Cloud instances that
    provide these capabilities will be used. For example, if you specify both L4 and T4 chips, Amazon Web Services
    Deadline Cloud will use Amazon EC2 instances that have either the L4 or the T4 chip installed. You must specify at
    least one accelerator selection. You cannot specify the same accelerator name multiple times in the selections list.
    All accelerators in the selections must use the same runtime version."""

    count: Optional[AcceleratorCountRange] = UNSET


class AcceleratorCapabilitiesDict(TypedDict):
    selections: list[AcceleratorSelectionDict]
    count: NotRequired[AcceleratorCountRangeDict]
