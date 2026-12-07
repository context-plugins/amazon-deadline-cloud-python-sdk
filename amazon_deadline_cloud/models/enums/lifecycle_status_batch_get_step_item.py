from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStatusBatchGetStepItem(str, Enum):
    """The life cycle status of the step."""

    CREATE_COMPLETE = "CREATE_COMPLETE"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_FAILED = "UPDATE_FAILED"
    UPDATE_SUCCEEDED = "UPDATE_SUCCEEDED"

    __str__ = str.__str__


LifecycleStatusBatchGetStepItemOrStr: TypeAlias = Annotated[
    LifecycleStatusBatchGetStepItem | str, open_enum_validator(LifecycleStatusBatchGetStepItem)
]
