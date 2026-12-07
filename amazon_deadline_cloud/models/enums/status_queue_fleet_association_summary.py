from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusQueueFleetAssociationSummary(str, Enum):
    """The status of task scheduling in the queue-fleet association. ACTIVE–Association is active.
    STOP_SCHEDULING_AND_COMPLETE_TASKS–Association has stopped scheduling new tasks and is completing current tasks.
    STOP_SCHEDULING_AND_CANCEL_TASKS–Association has stopped scheduling new tasks and is canceling current tasks.
    STOPPED–Association has been stopped."""

    ACTIVE = "ACTIVE"
    STOP_SCHEDULING_AND_COMPLETE_TASKS = "STOP_SCHEDULING_AND_COMPLETE_TASKS"
    STOP_SCHEDULING_AND_CANCEL_TASKS = "STOP_SCHEDULING_AND_CANCEL_TASKS"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusQueueFleetAssociationSummaryOrStr: TypeAlias = Annotated[
    StatusQueueFleetAssociationSummary | str, open_enum_validator(StatusQueueFleetAssociationSummary)
]
