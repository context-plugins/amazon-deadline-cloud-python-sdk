from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTaskRunStatusVariantDhwgbs(str, Enum):
    """The task status to update the job's tasks to."""

    READY = "READY"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    SUSPENDED = "SUSPENDED"
    PENDING = "PENDING"

    __str__ = str.__str__


TargetTaskRunStatusVariantDhwgbsOrStr: TypeAlias = Annotated[
    TargetTaskRunStatusVariantDhwgbs | str, open_enum_validator(TargetTaskRunStatusVariantDhwgbs)
]
