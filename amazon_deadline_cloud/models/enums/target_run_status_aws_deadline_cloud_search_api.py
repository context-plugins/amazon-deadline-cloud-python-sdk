from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetRunStatusAwsDeadlineCloudSearchApi(str, Enum):
    """The run status that the task is being updated to."""

    READY = "READY"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    SUSPENDED = "SUSPENDED"
    PENDING = "PENDING"

    __str__ = str.__str__


TargetRunStatusAwsDeadlineCloudSearchApiOrStr: TypeAlias = Annotated[
    TargetRunStatusAwsDeadlineCloudSearchApi | str, open_enum_validator(TargetRunStatusAwsDeadlineCloudSearchApi)
]
