from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultBudgetActionFarmsQueues20231012Request(str, Enum):
    """The default action to take on a queue if a budget isn't configured."""

    NONE = "NONE"
    STOP_SCHEDULING_AND_COMPLETE_TASKS = "STOP_SCHEDULING_AND_COMPLETE_TASKS"
    STOP_SCHEDULING_AND_CANCEL_TASKS = "STOP_SCHEDULING_AND_CANCEL_TASKS"

    __str__ = str.__str__


DefaultBudgetActionFarmsQueues20231012RequestOrStr: TypeAlias = Annotated[
    DefaultBudgetActionFarmsQueues20231012Request | str,
    open_enum_validator(DefaultBudgetActionFarmsQueues20231012Request),
]
