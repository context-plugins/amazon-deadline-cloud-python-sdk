from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PersistentVolumeConfiguration(SdkBaseModel):
    size_gi_b: Optional[int] = Field(default=UNSET, alias="sizeGiB")
    """The persistent volume size in GiB. The default is 250."""

    iops: Optional[int] = UNSET
    """The IOPS per persistent volume. The default is 3000."""

    throughput_mi_b: Optional[int] = Field(default=UNSET, alias="throughputMiB")
    """The throughput per persistent volume in MiB. The default is 125."""

    mount_path: str = Field(alias="mountPath")
    """The file system path where the persistent volume is mounted on the worker instance."""

    last_used_ttl_hours: Optional[int] = Field(default=UNSET, alias="lastUsedTtlHours")
    """The number of hours a persistent volume can remain unused before it is deleted. The default is 12."""


class PersistentVolumeConfigurationDict(TypedDict):
    size_gi_b: NotRequired[int]
    iops: NotRequired[int]
    throughput_mi_b: NotRequired[int]
    mount_path: str
    last_used_ttl_hours: NotRequired[int]
