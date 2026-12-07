from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDeadlineCloudOperationsApi(str, Enum):
    """The status of the session action."""

    ASSIGNED = "ASSIGNED"
    RUNNING = "RUNNING"
    CANCELING = "CANCELING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    INTERRUPTED = "INTERRUPTED"
    CANCELED = "CANCELED"
    NEVER_ATTEMPTED = "NEVER_ATTEMPTED"
    SCHEDULED = "SCHEDULED"
    RECLAIMING = "RECLAIMING"
    RECLAIMED = "RECLAIMED"

    __str__ = str.__str__


StatusAwsDeadlineCloudOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsDeadlineCloudOperationsApi | str, open_enum_validator(StatusAwsDeadlineCloudOperationsApi)
]
