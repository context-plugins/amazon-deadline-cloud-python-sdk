from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStatusBatchGetSessionItem(str, Enum):
    """The life cycle status of the session."""

    STARTED = "STARTED"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_SUCCEEDED = "UPDATE_SUCCEEDED"
    UPDATE_FAILED = "UPDATE_FAILED"
    ENDED = "ENDED"

    __str__ = str.__str__


LifecycleStatusBatchGetSessionItemOrStr: TypeAlias = Annotated[
    LifecycleStatusBatchGetSessionItem | str, open_enum_validator(LifecycleStatusBatchGetSessionItem)
]
