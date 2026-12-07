from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTaskRunStatusFarmsQueuesJobsJobIdStepsStepId20231012Request(str, Enum):
    """The task status to update the step's tasks to."""

    READY = "READY"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    SUSPENDED = "SUSPENDED"
    PENDING = "PENDING"

    __str__ = str.__str__


TargetTaskRunStatusFarmsQueuesJobsJobIdStepsStepId20231012RequestOrStr: TypeAlias = Annotated[
    TargetTaskRunStatusFarmsQueuesJobsJobIdStepsStepId20231012Request | str,
    open_enum_validator(TargetTaskRunStatusFarmsQueuesJobsJobIdStepsStepId20231012Request),
]
