from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDeadlineCloudFleetsApi(str, Enum):
    """The status of the fleet."""

    ACTIVE = "ACTIVE"
    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


StatusAwsDeadlineCloudFleetsApiOrStr: TypeAlias = Annotated[
    StatusAwsDeadlineCloudFleetsApi | str, open_enum_validator(StatusAwsDeadlineCloudFleetsApi)
]
