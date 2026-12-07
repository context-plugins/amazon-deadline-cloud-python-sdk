from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleStatusSessionSummary(str, Enum):
    """The life cycle status for the session."""

    STARTED = "STARTED"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_SUCCEEDED = "UPDATE_SUCCEEDED"
    UPDATE_FAILED = "UPDATE_FAILED"
    ENDED = "ENDED"

    __str__ = str.__str__


LifecycleStatusSessionSummaryOrStr: TypeAlias = Annotated[
    LifecycleStatusSessionSummary | str, open_enum_validator(LifecycleStatusSessionSummary)
]
