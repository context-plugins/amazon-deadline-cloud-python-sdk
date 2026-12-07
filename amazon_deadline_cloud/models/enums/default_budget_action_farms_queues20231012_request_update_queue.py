from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultBudgetActionFarmsQueues20231012RequestUpdateQueue(str, Enum):
    """The default action to take for a queue update if a budget isn't configured."""

    NONE = "NONE"
    STOP_SCHEDULING_AND_COMPLETE_TASKS = "STOP_SCHEDULING_AND_COMPLETE_TASKS"
    STOP_SCHEDULING_AND_CANCEL_TASKS = "STOP_SCHEDULING_AND_CANCEL_TASKS"

    __str__ = str.__str__


DefaultBudgetActionFarmsQueues20231012RequestUpdateQueueOrStr: TypeAlias = Annotated[
    DefaultBudgetActionFarmsQueues20231012RequestUpdateQueue | str,
    open_enum_validator(DefaultBudgetActionFarmsQueues20231012RequestUpdateQueue),
]
