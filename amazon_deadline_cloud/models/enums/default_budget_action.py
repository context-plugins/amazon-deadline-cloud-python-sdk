from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultBudgetAction(str, Enum):
    """The default action taken on a queue if a budget wasn't configured."""

    NONE = "NONE"
    STOP_SCHEDULING_AND_COMPLETE_TASKS = "STOP_SCHEDULING_AND_COMPLETE_TASKS"
    STOP_SCHEDULING_AND_CANCEL_TASKS = "STOP_SCHEDULING_AND_CANCEL_TASKS"

    __str__ = str.__str__


DefaultBudgetActionOrStr: TypeAlias = Annotated[DefaultBudgetAction | str, open_enum_validator(DefaultBudgetAction)]
