from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2EbsVolume(SdkBaseModel):
    size_gi_b: Optional[int] = Field(default=UNSET, alias="sizeGiB")
    """The EBS volume size in GiB."""

    iops: Optional[int] = UNSET
    """The IOPS per volume."""

    throughput_mi_b: Optional[int] = Field(default=UNSET, alias="throughputMiB")
    """The throughput per volume in MiB."""


class Ec2EbsVolumeDict(TypedDict):
    size_gi_b: NotRequired[int]
    iops: NotRequired[int]
    throughput_mi_b: NotRequired[int]
