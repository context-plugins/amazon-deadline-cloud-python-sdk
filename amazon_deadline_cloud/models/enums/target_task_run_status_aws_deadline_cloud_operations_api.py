from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTaskRunStatusAwsDeadlineCloudOperationsApi(str, Enum):
    """The task status to start with on the job."""

    READY = "READY"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    SUSPENDED = "SUSPENDED"
    PENDING = "PENDING"

    __str__ = str.__str__


TargetTaskRunStatusAwsDeadlineCloudOperationsApiOrStr: TypeAlias = Annotated[
    TargetTaskRunStatusAwsDeadlineCloudOperationsApi | str,
    open_enum_validator(TargetTaskRunStatusAwsDeadlineCloudOperationsApi),
]
