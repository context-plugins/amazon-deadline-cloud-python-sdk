from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsDeadlineCloudFleetsApi(str, Enum):
    """The Amazon EC2 instance type."""

    ON_DEMAND = "on-demand"
    SPOT = "spot"
    WAIT_AND_SAVE = "wait-and-save"

    __str__ = str.__str__


TypeAwsDeadlineCloudFleetsApiOrStr: TypeAlias = Annotated[
    TypeAwsDeadlineCloudFleetsApi | str, open_enum_validator(TypeAwsDeadlineCloudFleetsApi)
]
