from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListBudgets(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusListBudgetsOrStr: TypeAlias = Annotated[StatusListBudgets | str, open_enum_validator(StatusListBudgets)]
