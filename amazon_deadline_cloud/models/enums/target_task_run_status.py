from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTaskRunStatus(str, Enum):
    """The task status with which the job started."""

    READY = "READY"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    SUSPENDED = "SUSPENDED"
    PENDING = "PENDING"

    __str__ = str.__str__


TargetTaskRunStatusOrStr: TypeAlias = Annotated[TargetTaskRunStatus | str, open_enum_validator(TargetTaskRunStatus)]
