from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBudgetActionToRemove(str, Enum):
    """The type of budget action to remove."""

    STOP_SCHEDULING_AND_COMPLETE_TASKS = "STOP_SCHEDULING_AND_COMPLETE_TASKS"
    STOP_SCHEDULING_AND_CANCEL_TASKS = "STOP_SCHEDULING_AND_CANCEL_TASKS"

    __str__ = str.__str__


TypeBudgetActionToRemoveOrStr: TypeAlias = Annotated[
    TypeBudgetActionToRemove | str, open_enum_validator(TypeBudgetActionToRemove)
]
