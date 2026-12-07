from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStatusWorkerSessionSummary(str, Enum):
    """The life cycle status for the worker's session."""

    STARTED = "STARTED"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_SUCCEEDED = "UPDATE_SUCCEEDED"
    UPDATE_FAILED = "UPDATE_FAILED"
    ENDED = "ENDED"

    __str__ = str.__str__


LifecycleStatusWorkerSessionSummaryOrStr: TypeAlias = Annotated[
    LifecycleStatusWorkerSessionSummary | str, open_enum_validator(LifecycleStatusWorkerSessionSummary)
]
