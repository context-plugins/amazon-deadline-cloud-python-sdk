from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskRunStatusBatchGetStepItem(str, Enum):
    """The task run status for the step."""

    PENDING = "PENDING"
    READY = "READY"
    ASSIGNED = "ASSIGNED"
    STARTING = "STARTING"
    SCHEDULED = "SCHEDULED"
    INTERRUPTING = "INTERRUPTING"
    RUNNING = "RUNNING"
    SUSPENDED = "SUSPENDED"
    CANCELED = "CANCELED"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    NOT_COMPATIBLE = "NOT_COMPATIBLE"

    __str__ = str.__str__


TaskRunStatusBatchGetStepItemOrStr: TypeAlias = Annotated[
    TaskRunStatusBatchGetStepItem | str, open_enum_validator(TaskRunStatusBatchGetStepItem)
]
