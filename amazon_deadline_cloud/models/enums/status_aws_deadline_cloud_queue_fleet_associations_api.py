from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDeadlineCloudQueueFleetAssociationsApi(str, Enum):
    """The status of the queue-fleet association."""

    ACTIVE = "ACTIVE"
    STOP_SCHEDULING_AND_COMPLETE_TASKS = "STOP_SCHEDULING_AND_COMPLETE_TASKS"
    STOP_SCHEDULING_AND_CANCEL_TASKS = "STOP_SCHEDULING_AND_CANCEL_TASKS"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusAwsDeadlineCloudQueueFleetAssociationsApiOrStr: TypeAlias = Annotated[
    StatusAwsDeadlineCloudQueueFleetAssociationsApi | str,
    open_enum_validator(StatusAwsDeadlineCloudQueueFleetAssociationsApi),
]
