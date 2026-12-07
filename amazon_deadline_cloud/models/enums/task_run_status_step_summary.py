from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskRunStatusStepSummary(str, Enum):
    """The task run status for the job. PENDING–pending and waiting for resources. READY–ready to process.
    ASSIGNED–assigned and will run next on a worker. SCHEDULED–scheduled to run on a worker. INTERRUPTING–being
    interrupted. RUNNING–running on a worker. SUSPENDED–the task is suspended. CANCELED–the task has been canceled.
    FAILED–the task has failed. SUCCEEDED–the task has succeeded."""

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


TaskRunStatusStepSummaryOrStr: TypeAlias = Annotated[
    TaskRunStatusStepSummary | str, open_enum_validator(TaskRunStatusStepSummary)
]
