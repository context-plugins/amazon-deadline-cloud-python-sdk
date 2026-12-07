from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDeadlineCloudQueuesApi(str, Enum):
    """The status of the queue. ACTIVE–The queue is active. SCHEDULING–The queue is scheduling. SCHEDULING_BLOCKED–The
    queue scheduling is blocked. See the provided reason."""

    IDLE = "IDLE"
    SCHEDULING = "SCHEDULING"
    SCHEDULING_BLOCKED = "SCHEDULING_BLOCKED"

    __str__ = str.__str__


StatusAwsDeadlineCloudQueuesApiOrStr: TypeAlias = Annotated[
    StatusAwsDeadlineCloudQueuesApi | str, open_enum_validator(StatusAwsDeadlineCloudQueuesApi)
]
