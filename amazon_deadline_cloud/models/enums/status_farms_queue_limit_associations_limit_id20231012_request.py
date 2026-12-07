from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFarmsQueueLimitAssociationsLimitId20231012Request(str, Enum):
    """Sets the status of the limit. You can mark the limit active, or you can stop usage of the limit and either
    complete existing tasks or cancel any existing tasks immediately."""

    ACTIVE = "ACTIVE"
    STOP_LIMIT_USAGE_AND_COMPLETE_TASKS = "STOP_LIMIT_USAGE_AND_COMPLETE_TASKS"
    STOP_LIMIT_USAGE_AND_CANCEL_TASKS = "STOP_LIMIT_USAGE_AND_CANCEL_TASKS"

    __str__ = str.__str__


StatusFarmsQueueLimitAssociationsLimitId20231012RequestOrStr: TypeAlias = Annotated[
    StatusFarmsQueueLimitAssociationsLimitId20231012Request | str,
    open_enum_validator(StatusFarmsQueueLimitAssociationsLimitId20231012Request),
]
