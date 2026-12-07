from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusQueueSummary(str, Enum):
    """That status of the queue."""

    IDLE = "IDLE"
    SCHEDULING = "SCHEDULING"
    SCHEDULING_BLOCKED = "SCHEDULING_BLOCKED"

    __str__ = str.__str__


StatusQueueSummaryOrStr: TypeAlias = Annotated[StatusQueueSummary | str, open_enum_validator(StatusQueueSummary)]
