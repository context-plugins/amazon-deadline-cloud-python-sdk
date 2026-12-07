from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeResponseBudgetAction(str, Enum):
    """The action taken on the budget once scheduling stops."""

    STOP_SCHEDULING_AND_COMPLETE_TASKS = "STOP_SCHEDULING_AND_COMPLETE_TASKS"
    STOP_SCHEDULING_AND_CANCEL_TASKS = "STOP_SCHEDULING_AND_CANCEL_TASKS"

    __str__ = str.__str__


TypeResponseBudgetActionOrStr: TypeAlias = Annotated[
    TypeResponseBudgetAction | str, open_enum_validator(TypeResponseBudgetAction)
]
