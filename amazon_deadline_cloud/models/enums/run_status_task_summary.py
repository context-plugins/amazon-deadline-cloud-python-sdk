from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RunStatusTaskSummary(str, Enum):
    """The run status of the task."""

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


RunStatusTaskSummaryOrStr: TypeAlias = Annotated[RunStatusTaskSummary | str, open_enum_validator(RunStatusTaskSummary)]
