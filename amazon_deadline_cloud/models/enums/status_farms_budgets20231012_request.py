from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFarmsBudgets20231012Request(str, Enum):
    """Updates the status of the budget. ACTIVE–The budget is being evaluated. INACTIVE–The budget is inactive. This can
    include Expired, Canceled, or deleted Deleted statuses."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusFarmsBudgets20231012RequestOrStr: TypeAlias = Annotated[
    StatusFarmsBudgets20231012Request | str, open_enum_validator(StatusFarmsBudgets20231012Request)
]
