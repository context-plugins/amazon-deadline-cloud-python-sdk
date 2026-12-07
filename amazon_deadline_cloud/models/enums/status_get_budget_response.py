from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetBudgetResponse(str, Enum):
    """The status of the budget. ACTIVE–Get a budget being evaluated. INACTIVE–Get an inactive budget. This can include
    expired, canceled, or deleted statuses."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusGetBudgetResponseOrStr: TypeAlias = Annotated[
    StatusGetBudgetResponse | str, open_enum_validator(StatusGetBudgetResponse)
]
