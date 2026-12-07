from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTaskRunStatusBatchGetStepItem(str, Enum):
    """The task status to start with on the step."""

    READY = "READY"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    SUSPENDED = "SUSPENDED"
    PENDING = "PENDING"

    __str__ = str.__str__


TargetTaskRunStatusBatchGetStepItemOrStr: TypeAlias = Annotated[
    TargetTaskRunStatusBatchGetStepItem | str, open_enum_validator(TargetTaskRunStatusBatchGetStepItem)
]
