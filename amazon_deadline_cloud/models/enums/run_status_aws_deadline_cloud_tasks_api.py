from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RunStatusAwsDeadlineCloudTasksApi(str, Enum):
    """The run status for the task."""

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


RunStatusAwsDeadlineCloudTasksApiOrStr: TypeAlias = Annotated[
    RunStatusAwsDeadlineCloudTasksApi | str, open_enum_validator(RunStatusAwsDeadlineCloudTasksApi)
]
