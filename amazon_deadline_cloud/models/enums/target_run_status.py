from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetRunStatus(str, Enum):
    """The run status with which to start the task."""

    READY = "READY"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    SUSPENDED = "SUSPENDED"
    PENDING = "PENDING"

    __str__ = str.__str__


TargetRunStatusOrStr: TypeAlias = Annotated[TargetRunStatus | str, open_enum_validator(TargetRunStatus)]
