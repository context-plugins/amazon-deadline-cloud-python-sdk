from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFarmsQueueFleetAssociationsFleetId20231012Request(str, Enum):
    """The status to update."""

    ACTIVE = "ACTIVE"
    STOP_SCHEDULING_AND_COMPLETE_TASKS = "STOP_SCHEDULING_AND_COMPLETE_TASKS"
    STOP_SCHEDULING_AND_CANCEL_TASKS = "STOP_SCHEDULING_AND_CANCEL_TASKS"

    __str__ = str.__str__


StatusFarmsQueueFleetAssociationsFleetId20231012RequestOrStr: TypeAlias = Annotated[
    StatusFarmsQueueFleetAssociationsFleetId20231012Request | str,
    open_enum_validator(StatusFarmsQueueFleetAssociationsFleetId20231012Request),
]
