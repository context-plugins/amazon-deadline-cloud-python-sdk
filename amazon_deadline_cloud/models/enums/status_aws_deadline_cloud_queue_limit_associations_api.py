from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDeadlineCloudQueueLimitAssociationsApi(str, Enum):
    """The current status of the limit."""

    ACTIVE = "ACTIVE"
    STOP_LIMIT_USAGE_AND_COMPLETE_TASKS = "STOP_LIMIT_USAGE_AND_COMPLETE_TASKS"
    STOP_LIMIT_USAGE_AND_CANCEL_TASKS = "STOP_LIMIT_USAGE_AND_CANCEL_TASKS"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusAwsDeadlineCloudQueueLimitAssociationsApiOrStr: TypeAlias = Annotated[
    StatusAwsDeadlineCloudQueueLimitAssociationsApi | str,
    open_enum_validator(StatusAwsDeadlineCloudQueueLimitAssociationsApi),
]
